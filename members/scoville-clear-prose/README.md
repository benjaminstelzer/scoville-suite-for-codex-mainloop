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

- It loads on its own for prose that a person will read, from a chat answer or
  a coding report to an email, an essay or a story. It stays out of answers of
  a few words and of code alone.
- An answer or a report starts with the result and with any decision the model
  needs from you. Names and abbreviations that the model made up during the
  work get explained or replaced.
- The model keeps "that", articles and linking words where a sentence could be
  misread without them, spells out the relation in a row of nouns, and splits a
  sentence that hangs detail after detail on its statement.
- Where a thing got a verb that belongs to people, or an image stood in for a
  plain statement, the model says the plain thing.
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

## Configuration

The model reads the Skill once per session, and only when it decides that the
Skill applies. If you want the rules for its chat answers to hold in every
session from the first reply, and after a long session has been summarized,
give your agent this request:

```text
Add the block below to my global agent instructions: to
~/.codex/AGENTS.md. Create the file if it is missing, keep everything already in it, and don't add the block a second time.
Tell me which file you changed.

### Clear prose in chat

Write so that I follow every sentence on the first reading. I have not seen
your reasoning, your tool calls or the files you opened.
- Start with the answer or the result. If a condition changes it or you need
  a decision from me, say so next, in a sentence of its own.
- Call things by the names I or the source use. Say what a label, an
  abbreviation, a file or a setting is when you first mention one I don't know.
- Keep "that", articles and linking words where a sentence could be misread
  without them. Write out "+", "/" and arrows between words.
- Split a sentence that hangs several details after its statement.
- Don't give a thing a verb for people, such as "the check decides". Say what
  happens. Where a plain phrase says the same as an image, use the plain phrase.
- Where ideas connect, write a paragraph. Keep lists for separate items.
- For a text you write or revise for me, also use Scoville Clear Prose.
```

## Background

The study "Why is AI-generated language so hard to understand?" by Clark,
Martin and Mahowald ([arXiv 2610.29162](https://arxiv.org/abs/2610.29162))
counts the habits that make the text of current models hard to read. The aim,
Claudish to English, takes its name from gvzdv's plugin
[claudish-to-english](https://github.com/gvzdv/claudish-to-english), which has a
second model rewrite each answer. Clear Prose changes what the model writes in
the first place.

In a blind check of advice conversations, the judging models Claude Opus 4.6,
Claude Opus 5.5 and Claude Fable 5.2 counted the hard-to-read constructions per
100 words: 0.40 without the Skill and 0.13 with it for Claude Opus 5.5, 0.53
and 0.22 for Claude Fable 5.2, 0.17 and 0.09 for GPT-6.2 Sol, and 0.31 and 0.08
for GPT-6.2 Astra.

The [full instructions](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/packages/scoville-clear-prose/scoville-clear-prose/SKILL.md) are what the agent reads. The
[development notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-clear-prose/development/README.md)
have the test tables and all sources, including the guides by Anthropic and
OpenAI.

## Developer links

[Source](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-clear-prose) | [Tests](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/development/tests/test_build_suite.py) | [Notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-clear-prose/development/README.md)

## License

MIT. See [LICENSE](LICENSE).
