# Development

The [source](../scoville-clear-prose/) lives in the suite. Install the built package.

## Sources

- Clark, Martin and Mahowald, "Why is AI-generated language so hard to
  understand?" ([arXiv 2610.29162v1](https://arxiv.org/abs/2610.29162v1)).
  The study is English only and measures six features that frontier models
  over-use: unusual word sequences, long dependencies, object relative clauses
  without "that", stacked nouns, verbs made from nouns, and inanimate subjects
  with verbs for living or thinking subjects. It finds the effect strongest in
  multi-turn chat and coding sessions and smaller in single essays. It has no
  comprehension experiment with human readers and does not test whether an
  instruction changes the behaviour. The German section of the Skill is a
  transfer, not a finding of the study.
- Anthropic, "Prompting Claude Fable 5.1", section "Writing density": a
  metaphor or flourish where a direct statement was available.

## How it was measured

Each writer wrote the same tasks without the Skill and with it, three runs
per condition: two short team messages, a manual page, a technical blog post,
an explanation, three social posts and a page of a novel, and revisions of
20 sentences. Six of the 20 sentences need no change and show needless edits.
Three judging models (Claude Opus 4.6, Claude Opus 5.5, Claude Fable 5.2) read
the texts without knowing the condition and counted constructions of seven
kinds. A construction counts only with a quote of at most twelve words that
is an exact part of the text. The judges give no ranking. Writers and judges
ran at medium reasoning effort. The texts, judge answers and scripts are kept
in a private measurement repository.

## Results

Counted constructions per text, mean of the three judges, measured on
30 November 2026.

| Writer | Tasks without | Tasks with | Essays without | Essays with |
| --- | --- | --- | --- | --- |
| Claude Opus 5.5 | 2.29 | 0.97 | 6.56 | 1.64 |
| Claude Fable 5.2 | 2.60 | 0.62 | 6.28 | 2.28 |
| GPT-6.2 Sol | 0.92 | 0.59 | 1.81 | 0.81 |

Control sentences returned unchanged, of 18: Claude Opus 5.5 18 with the Skill
and 15 without, Claude Fable 5.2 18 and 15, GPT-6.2 Sol 17 and 16.

The same texts without the Skill got 2.03 to 2.29 counted constructions for
Claude Opus 5.5 in different judging passes, so differences of a few tenths
between two versions of the Skill are within the spread. After this
measurement the rules for revisions and for writing from notes changed; a
check of the revisions and the manual page showed no added meaning changes
and fewer invented details in the manual (Claude Opus 5.5 3.3 to 0.7 per text,
GPT-6.2 Sol 4.7 to 2.8, Claude Fable 5.2 unchanged at about 2).

Sessions with eleven requests in a row were measured with an earlier version:
the count stayed below the count without the Skill in 11 of 12 cells.
