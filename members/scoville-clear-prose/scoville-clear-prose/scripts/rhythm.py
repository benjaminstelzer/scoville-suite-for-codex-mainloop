"""Local sentence rhythm diagnostics for German and English prose."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys
from statistics import mean, median, pstdev

WORDS = re.compile(r"\d+(?:[.,:]\d+)*|[^\W\d_]+(?:[-’'][^\W\d_]+)*")
BOUNDARY = re.compile(r"""[.!?…]+[”’“»«"')\]]*(?=\s|$)""")
SHORT = re.compile(
    r"(?:\b(?:Dr|Prof|Frau Dr|Mrs|Mr|Ms|St|bzw|ca|Nr|Abs|vgl|Abb|ggf|inkl|vs|e\.g|i\.e|z\.\s?B|u\.\s?a|d\.\s?h|a\.\s?m|p\.\s?m)|(?-i:\b[A-ZÄÖÜ]))\.$",
    re.I,
)
DATE = re.compile(
    r"\b\d{1,2}\.\s*(?:Jan|Feb|Mär|Mai|Mrz|Apr|Jun|Jul|Aug|Sep|Okt|Nov|Dez|\d{1,2}\.)",
    re.I,
)
NONPROSE = re.compile(
    r"^(?:#{1,6}\s|[>|]|[*+•]\s|[-–—]\s|\(?\d+[.)]\s|[a-zA-Z]\)\s|(?:https?://|www\.)|={3,}$|-{3,}$)"
)
SALUTE = re.compile(
    r"^(?:hallo|liebe[rns]?|guten (?:tag|morgen|abend)|dear|hello|hi|hey)\b[^.!?]{0,48}[,!]?$\s*|^(?:bis (?:bald|dann|morgen)|viele grüße|herzliche grüße|mit freundlichen grüßen|regards|best(?: wishes)?|cheers|kind regards|see you soon)[,!]?$",
    re.I,
)
QUOTED = re.compile(r"""[„“”«»"‘]|(?:^|\s)'[^']+'""")
QUESTION = {
    "de": "Klingt diese Stelle beim Lesen gleichförmig oder passt der Takt zur Stimme? Nur bei einem hörbaren Problem den betroffenen Gedanken überarbeiten. Bedeutung, Zitate, Bedingungen und nötige Einzelschritte bewahren. Unverändert lassen ist eine gültige Entscheidung.",
    "en": "Does the passage sound monotonous, or does the beat suit the voice? Revise only a thought that sounds awkward. Preserve meaning, quotations, conditions and necessary steps. Keeping the original is fine.",
}

REVISION = {
    "de": "Schreibe eine zweite Fassung der markierten Stelle. Verbinde Gedanken, die beim Sprechen zusammengehören. Gib einem wichtigen Gedanken dort einen eigenen Satz, wo er Gewicht braucht. Bewahre Stimme, Absatzgrenzen, alle Angaben, Bedingungen, Unsicherheiten und Zitate. Erfinde nichts. Gib ausschließlich die vollständige Ersatzpassage aus.",
    "en": "Write an alternative to the marked passage. Join thoughts that would come out in one breath. Give a point its own sentence where it needs emphasis. Preserve the voice, paragraph breaks, every detail, condition, uncertainty and quotation. Invent nothing. Return only the complete replacement passage.",
}


def blocks(text):
    """Match spans in the original rather than concatenating separate paragraphs."""
    fence = None
    start = end = pos = 0
    for line in text.splitlines(keepends=True):
        stripped = line.strip()
        offset = pos
        pos += len(line)
        opening = stripped.startswith(("~~~", chr(96) * 3))
        skip = (
            opening
            or fence
            or not stripped
            or NONPROSE.search(stripped)
            or SALUTE.fullmatch(stripped)
            or line.startswith(("    ", "\t"))
        )
        if opening:
            if not fence:
                fence = stripped[:3]
            elif stripped.startswith(fence):
                fence = None
        if skip:
            if end > start:
                yield start, end
            start = end = pos
        else:
            if start == end:
                start = offset + len(line) - len(line.lstrip())
            end = offset + len(line.rstrip())
    if end > start:
        yield start, end


def spans(text, begin, end, lang):
    left = begin
    for m in BOUNDARY.finditer(text, begin, end):
        right = m.end()
        if right < end and m.group() == ".":
            prev = text[left:right]
            following = text[right:end].lstrip()
            if (
                SHORT.search(prev) and not re.search(r"\b[ap]\.m\.$", prev, re.I)
            ) or re.search(r"\b(?:z|u|d|i|e)\.$", prev):
                continue
            if re.search(r"\b[ap]\.m\.$", prev, re.I) and following[:1].islower():
                continue
            if lang == "de" and re.search(r"\b\d{1,2}\.$", prev):
                if (
                    DATE.match(prev.split()[-1] + " " + following)
                    or following[:1].islower()
                ):
                    continue
        if right <= left:
            continue
        if WORDS.search(text, left, right):
            yield left, right
        left = right
        while left < end and text[left].isspace():
            left += 1
    if left < end and WORDS.search(text, left, end):
        yield left, end


def windows(group):
    for i in range(len(group) - 3):
        part = group[i : i + 4]
        if any(s["quoted"] for s in part):
            continue
        lens = [s["words"] for s in part]
        if min(lens) < 4:
            continue
        openings = Counter(s["tokens"][0] for s in part)
        pairs = Counter(p for s in part for p in set(zip(s["tokens"], s["tokens"][1:])))
        echo = max(openings.values()) >= 2 or max(pairs.values(), default=0) >= 2
        span = max(lens) - min(lens)
        limit = max(2, round(median(lens) * 0.30))
        yield dict(
            start=part[0]["start"],
            end=part[-1]["end"],
            paragraph=part[0]["paragraph"],
            lengths=lens,
            spread=span,
            limit=limit,
            echo=echo,
            flag=span <= limit and echo,
            similar=span <= limit,
        )


def inspect(text, lang):
    if lang not in QUESTION:
        raise ValueError("Use de or en")
    rows = []
    tests = []
    for n, (b, e) in enumerate(blocks(text), 1):
        group = []
        in_quote = False
        for i, j in spans(text, b, e, lang):
            s = text[i:j]
            tokens = WORDS.findall(s.casefold())
            if not tokens or (
                len(tokens) == 1 and not re.search(r"[.!?]", s) and not group
            ):
                continue
            quoted = in_quote or bool(QUOTED.search(s))
            if len(re.findall(r'[„“”«»"]', s)) % 2:
                in_quote = not in_quote
            group.append(
                dict(
                    start=i,
                    end=j,
                    paragraph=n,
                    words=len(tokens),
                    tokens=tokens,
                    quoted=quoted,
                )
            )
        rows.extend(group)
        tests.extend(windows(group))
    return rows, tests


# Lower deciles in the local reference samples. Descriptive, not quality targets.
LIMITS = {"de": (0.277, 0.299), "en": (0.304, 0.336)}
# Lower deciles across 588 eligible six-sentence runs in 94 German articles.
SOL_DE_SIX = (0.260, 0.300)


def runs(text, rows, lang, *, size=8, limits=None):
    """Consecutive prose sentences. Never bridge excluded material."""
    spread, step = LIMITS[lang] if limits is None else limits
    for i in range(len(rows) - size + 1):
        group = rows[i : i + size]
        if any(s["quoted"] for s in group):
            continue
        if any(text[a["end"] : b["start"]].strip() for a, b in zip(group, group[1:])):
            continue
        sizes = [r["words"] for r in group]
        if min(sizes) < 3:
            continue
        average = mean(sizes)
        cv = pstdev(sizes) / average
        gap = mean(abs(a - b) for a, b in zip(sizes, sizes[1:])) / average
        yield dict(
            start=group[0]["start"],
            end=group[-1]["end"],
            paragraph=group[0]["paragraph"],
            flag=cv <= spread and gap <= step,
            cv=cv,
            step=gap,
            lengths=sizes,
        )


def analyze(text, lang, agent=False, *, sol_article=False):
    rows, tests = inspect(text, lang)
    long_windows = list(runs(text, rows, lang))
    selected = []
    # Keep one exact window per overlapping passage. Short spans are easier to edit.
    hits = [w for w in tests + long_windows if w["flag"]]
    if sol_article and lang == "de" and long_windows and not hits:
        for w in runs(text, rows, lang, size=6, limits=SOL_DE_SIX):
            if w["flag"]:
                hits.append({**w, "kind": "low_variation_six"})
                break
    for w in sorted(hits, key=lambda x: (len(x["lengths"]), x["start"])):
        if any(a["start"] < w["end"] and w["start"] < a["end"] for a in selected):
            continue
        selected.append(
            dict(
                start=w["start"],
                end=w["end"],
                paragraph=w["paragraph"],
                kind="echo" if "echo" in w else w.get("kind", "low_variation"),
            )
        )
    selected.sort(key=lambda item: item["start"])
    for s in selected:
        s["passage"] = text[s["start"] : s["end"]]
    status = (
        "no_prose"
        if not rows
        else "too_little_context"
        if not (tests or long_windows)
        else "review"
        if selected
        else "no_flag"
    )
    if agent:
        return {
            "status": status,
            "question": QUESTION[lang] if selected else None,
            "passages": [s["passage"] for s in selected],
        }
    lens = [s["words"] for s in rows]
    return dict(
        language=lang,
        status=status,
        sentences=len(rows),
        lengths=lens,
        mean=round(mean(lens), 2) if lens else None,
        sd=round(pstdev(lens), 2) if lens else None,
        cv=round(pstdev(lens) / mean(lens), 4) if lens else None,
        adjacent_gap=round(mean(abs(a - b) for a, b in zip(lens, lens[1:])), 2)
        if len(lens) > 1
        else None,
        windows=len(tests),
        similar=sum(t["similar"] for t in tests),
        flagged=sum(t["flag"] for t in tests),
        long_windows=len(long_windows),
        long_flagged=sum(t["flag"] for t in long_windows),
        passages=selected,
    )


# Quartiles and median of article-level CV, from the 83 held-out articles.
# Descriptive context for long drafts only. No ranking or acceptance rule.
ARTICLE_CV = {"de": (0.4388, 0.5160, 0.5583), "en": (0.4524, 0.5306, 0.6320)}


def compare(original, revision, lang, *, sol_article=False):
    """Compare two complete drafts. Positive deltas mean larger values only."""
    before, after = (
        analyze(doc, lang, sol_article=sol_article) for doc in (original, revision)
    )
    result = {}
    for draft in (before, after):
        draft["longest"] = max(draft["lengths"], default=None)
    for key in ("sentences", "mean", "sd", "cv", "adjacent_gap", "longest"):
        left, right = before[key], after[key]
        result[key] = dict(
            before=left,
            after=right,
            delta=None if None in (left, right) else round(right - left, 4),
        )
    return dict(
        language=lang,
        original_status=before["status"],
        revision_status=after["status"],
        metrics=result,
        lengths_before=before["lengths"],
        lengths_after=after["lengths"],
        archive_article_cv_quartiles=ARTICLE_CV[lang],
        remaining_passages=after["passages"],
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--lang", required=True, choices=["de", "en"])
    parser.add_argument(
        "--sol-article",
        action="store_true",
        help="Check or compare new German explanatory articles by GPT-6.2 Sol only",
    )
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument(
        "--agent", action="store_true", help="Only show passages and a review question"
    )
    modes.add_argument(
        "--alternative", action="store_true", help="Show passages and a revision prompt"
    )
    modes.add_argument(
        "--compare",
        type=Path,
        metavar="DRAFT",
        help="Compare with another complete draft",
    )
    args = parser.parse_args()

    def read_draft(path, argument):
        try:
            return path.read_bytes().decode("utf-8-sig")
        except (OSError, UnicodeDecodeError) as error:
            parser.error(f"{argument} {path}: {error}. Supply a readable UTF-8 text file.")

    text = read_draft(args.file, "file")
    if args.compare:
        result = compare(
            text,
            read_draft(args.compare, "--compare"),
            args.lang,
            sol_article=args.sol_article,
        )
    else:
        result = analyze(
            text, args.lang, args.agent or args.alternative, sol_article=args.sol_article
        )
    if args.alternative:
        result.pop("question")
        result["instruction"] = REVISION[args.lang] if result["passages"] else None
    sys.stdout.buffer.write(
        (json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    )


if __name__ == "__main__":
    main()
