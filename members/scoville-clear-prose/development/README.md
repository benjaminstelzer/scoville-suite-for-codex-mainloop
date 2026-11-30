# Development

The [source](../scoville-clear-prose/) lives in the suite. Install the built package.

The Skill has two parts. `SKILL.md` is read in every session and holds what the
model needs for its own answers, messages and reports. `references/texts.md` is
read only when the request is a text or a revision, and holds the rules for
revisions, for writing from notes, for length and for kinds of text. Each of
the three model lists holds the habits that remained under the general rules.

## Sources

What the rules rest on:

- Thomas Hikaru Clark, Matias B. Martin and Kyle Mahowald, "Why is AI-generated language so hard to understand?" ([arXiv 2610.29162](https://arxiv.org/abs/2610.29162), 21 October 2026). The study is English only. It measures six habits that frontier models over-use: unusual word sequences, long gaps between words that belong together, object relative clauses without "that", stacked nouns, verbs made from nouns, and things that act like people. It finds them most in chats and coding sessions and less in single essays. It has no comprehension experiment with human readers and does not test whether an instruction changes the behavior. The German section of the Skill carries the findings over to German and is not a finding of the study.
- Anthropic, ["Prompting Claude Fable 5.1"](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1#writing-density), section "Writing density": a metaphor or flourish where a direct statement was available.
- Anthropic, ["Prompting Claude Fable 5.2"](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2), section "Make reports easy to follow": write for a reader who has not seen the tool calls or the files, put the key points first, and use no term or abbreviation made up during the work.
- OpenAI, [guide for GPT-6.2 Astra and Sol](https://developers.openai.com/api/docs/guides/latest-model): the final answer is the user's first look at the work, without shorthand carried over from reasoning and tool calls.
- Jackson Kernion of Anthropic on X on 22 September 2026, on [Opus 5.5's writing](https://x.com/JacksonKernion/status/2102437423670325581) and on [where the habit comes from](https://x.com/JacksonKernion/status/2102460100732711186): training on math, code and explanations for other models, against which simple explanations for people have to be rewarded.

What started the project and what it was compared with:

- gvzdv, [claudish-to-english](https://github.com/gvzdv/claudish-to-english), a Claude Code plugin that shows a plain rewrite of each answer by a second model, and [its post on r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/comments/1vl0n1t/claude_code_plugin_for_translating_from_claudish/). The example in its README shows what a reader stumbles over in a report on a repository. Its rewrite is shorter and drops facts. Clear Prose changes what the model writes in the first place and keeps the content.
- Squintist, ["Why Is AI Writing So Bad?"](https://www.youtube.com/watch?v=Dn_CkF3Ptt0): retells the study and adds a count over 43 models in everyday conversations, where things act like people most often.
- u/Budget-Juggernaut-68 on r/ClaudeAI, ["Downgraded from Opus 5 to Opus 4.6 and it feels night and day"](https://www.reddit.com/r/ClaudeAI/comments/1voz6sm/downgraded_from_opus_5_to_opus_46_and_it_feels/), and [a thread on r/SillyTavernAI](https://www.reddit.com/r/SillyTavernAI/comments/1wnlomg/) about GPT's dry prose. Both are named in the video. In my own writing tasks Claude Opus 4.6 had more counted constructions than Claude Opus 5.5 and Claude Fable 5.2.

## How it was measured

Four writers wrote each task without the Skill and with it: Claude Opus 5.5,
Claude Fable 5.2, GPT-6.2 Sol and GPT-6.2 Astra, all at medium reasoning effort,
the Claude models in Claude Code and the GPT models in Codex. Three judging
models (Claude Opus 4.6, Claude Opus 5.5 and Claude Fable 5.2) read the texts
without knowing the condition and counted constructions that make a reader go
back: dropped words, stacked nouns, words far from the words they belong to,
verbs made from nouns, things that act like people and images in place of a
plain statement, made-up phrases, and sentences without a verb. For the
model's own answers they also counted packed sentences, symbols in place of
words, and short forms the reader was not given. A construction counts only
with a quote of at most twelve words that is an exact part of the text. The
judges give no ranking. The texts, judge answers and scripts are kept in a
private measurement repository.

The same texts get different counts in two judging passes, by up to a third.
Only numbers from the same pass compare, and the numbers below are a guide,
not an effect size.

## Results

Measured on 30 November 2026 with the published version. Each cell gives the
count without the Skill and with it, as the mean of the three judges.

The model's own answers, counted per 100 words:

| Test | Claude Opus 5.5 | Claude Fable 5.2 | GPT-6.2 Sol | GPT-6.2 Astra |
| --- | --- | --- | --- | --- |
| Advice conversations of four turns, German and English | 0.40 and 0.13 | 0.53 and 0.22 | 0.17 and 0.09 | 0.31 and 0.08 |
| Report on a repository, then a handover note | 0.43 and 0.12 | 0.57 and 0.22 | 0.23 and 0.18 | 0.33 and 0.21 |
| Working session with a commit message and a final report | 0.51 and 0.14 | 0.77 and 0.34 | not run | not run |

Texts written on request, counted per text:

| Test | Claude Opus 5.5 | Claude Fable 5.2 | GPT-6.2 Sol | GPT-6.2 Astra |
| --- | --- | --- | --- | --- |
| Seven writing tasks, from a team message to a page of a novel | 2.21 and 0.67 | 2.41 and 0.63 | 0.92 and 0.60 | 1.90 and 0.83 |
| Persuasive essays on three topics | 6.56 and 0.89 | 5.28 and 1.33 | 1.39 and 0.28 | 1.89 and 0.39 |

Revisions of 20 sentences in three runs:

| Measure | Claude Opus 5.5 | Claude Fable 5.2 | GPT-6.2 Sol | GPT-6.2 Astra |
| --- | --- | --- | --- | --- |
| Clear sentences returned unchanged, of 18 | 15 and 18 | 15 and 18 | 16 and 18 | 15 and 17 |
| Sentences in which both of the author's images survive, of 6 | 0 and 6 | 0 and 6 | 0 and 6 | 0 and 6 |
| Changed revisions in which a judge found the meaning changed | about half, and none | about a third, and none | about half, and at most 1 of 34 | about half, and at most 1 of 35 |

Invented details per text written from notes fell from 3.9 to 1.0 for Claude
Opus 5.5, from 2.8 to 1.0 for Claude Fable 5.2, from 1.4 to 0.7 for GPT-6.2 Sol
and from 1.3 to 0.7 for GPT-6.2 Astra.

Loading: in the measured runs every model opened the Skill and its list in the
first turn, and opened `references/texts.md` for texts and essays. Before a
handover note in a chat, the Claude models opened `references/texts.md` in
every run and the GPT models in about half of the runs.

## The description

Codex shows a model only about the first 246 characters of a Skill's
description. With a longer description, in which the kinds of text and the
instruction to load stood behind the cut, GPT-6.2 Astra opened the Skill for a
plain essay request in 0 to 2 of 9 runs. With the present description it
opened it in 18 of 18.
