# Scoville Clear Prose

Current models write text that is correct and still makes you read a sentence
twice. They drop "that" and other small words, stack three nouns where a short
phrase would do, and write that a parser "chokes" or a check "forgets"
something. Each of these saves a word or two, and the reader has to go back
for it. Clear Prose tells Claude Opus 5.5, Claude Fable 5.2 and GPT-6 models to
write German and English text that you follow on the first reading, and to
leave alone what the text says and how it sounds.

Scoville measures chili heat. Clear Prose keeps the heat in what you say and
out of the effort of reading it.

## How it works

- It is set up to load on its own whenever the answer is prose that a person
  will read: an answer in a chat, the messages and reports during coding, a
  commit message, documentation, an email, a blog post, an essay or a story.
  It stays out of answers of a few words and of code alone.
- An answer or a report starts with the result and with any decision the model
  needs from you. Names and abbreviations that the model made up during the
  work get explained or replaced.
- The model keeps "that", articles and linking words where a sentence could be misread
  without them, spells out the relation in a row of nouns, and splits a
  sentence that hangs detail after detail on its statement.
- Where a thing got a verb that belongs to people, or a metaphor stood in for a
  plain statement, the model says the plain thing. That holds for headings and for
  casual conversation too.
- In a revision it is told to change only the passages that cost effort, to
  keep facts, numbers, the degree of certainty, your terms and the images you
  chose on purpose, and to add nothing that your text does not state.
- Claude Opus 5.5, Claude Fable 5.2 and the GPT-6 models each read a short
  list of their own habits that remained under the general rules.
- It is not meant to hide that a model wrote the text.

## What it costs

In each session in which the model writes prose, it reads about 1,200 words of
instructions and a list of 100 to 270 words for its model. Before the final
report of a long session it reads the instructions again. When you ask for a
text or a revision, it reads about 1,250 more words. The texts themselves can get
a few words longer.

## How to use

Usually you do nothing. It loads for requests like these:

- "Why does the nightly export fail on the first of the month?"
- "Write the release note for the new search."
- "Revise this paragraph so that a new colleague understands it."

You can also call it by name with `$scoville-clear-prose` or
`/scoville-clear-prose` and the text or the writing task.

## Install

Needs no scripts, no network and no subagents.

It comes with the suite. Install every Skill from
[the suite's packages](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/packages) - partial
installations aren't supported.

## Limitations

- If the model's replies get harder to follow during a long session, ask it to
  apply Scoville Clear Prose again.

## Background

The study "Why is AI-generated language so hard to understand?" by Thomas
Hikaru Clark, Matias B. Martin and Kyle Mahowald
([arXiv 2610.29162](https://arxiv.org/abs/2610.29162)) counts the habits that
make the text of current models hard to read. Anthropic's guides for
[Claude Fable 5.1](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1#writing-density)
and [Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)
and OpenAI's [guide for GPT-6.2](https://developers.openai.com/api/docs/guides/latest-model)
say what to tell the models. The aim of Clear Prose, Claudish to English, takes its name from gvzdv's plugin [claudish-to-english](https://github.com/gvzdv/claudish-to-english). The plugin has a second model rewrite each
answer, where Clear Prose changes what the model writes in the first place.

In a blind check of advice conversations, the judging models Claude Opus 4.6, Claude Opus 5.5 and Claude Fable 5.2 counted the
hard-to-read constructions per 100 words: 0.40 without the Skill and 0.13 with
it for Claude Opus 5.5, 0.53 and 0.22 for Claude Fable 5.2, 0.17 and 0.09 for
GPT-6.2 Sol, and 0.31 and 0.08 for GPT-6.2 Astra.

The [full instructions](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/packages/scoville-clear-prose/scoville-clear-prose/SKILL.md) are what the agent reads.
The [development notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-clear-prose/development/README.md)
have the test tables and all sources.

## Developer links

[Source](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-clear-prose) | [Tests](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/development/tests/test_build_suite.py) | [Notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-clear-prose/development/README.md)

## License

MIT. See [LICENSE](LICENSE).
