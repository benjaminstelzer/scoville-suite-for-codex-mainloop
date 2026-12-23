# Scoville Clear Prose

You get to the end of a sentence, go back to the beginning and read it
again. The grammar is fine. Somewhere between the subject and the verb,
the model has explained three other things.

Clear Prose helps Claude Opus 5.6, Claude Fable 5.2 and GPT-6 models write
German and English that you can follow on the first reading. When you
ask for a revision, the facts and the voice should still be yours.

Scoville measures chili heat. If you wrote a sharp reply, it should still
be sharp after the edit.

## How it works

The agent uses Clear Prose for text people will read, from a quick
explanation of a bug to a letter, an article or a story. A reply of a
few words or code alone doesn't need it.

- In an answer or a report, the agent starts with the result. If it needs
  a decision from you, it tells you what you need to decide.
- A small word can save you a second reading. Compare “I knew the answer
  was wrong” with “I knew that the answer was wrong.”
  The model also checks how far apart the subject and verb are and whether
  a string of nouns hides the connection between them.
- In a revision, the agent changes the passages that make you stop and
  reread. It keeps your terms, figures, deliberate imagery and degree of
  certainty. “May have caused the error” still has to mean “may.”
- The model checks for habits specific to the way it writes. For instance,
  if a report says a check “forgot” something, what exactly went unchecked?

For a new explanatory article or personal essay that runs to several
paragraphs, the agent drafts from your brief. For German it reads a
passage in the same genre first. For English it skips the example.

The agent keeps the draft and measures sentence lengths locally. If
the tool flags a passage, the agent tries another way to write it.
It compares the figures for the passage and the whole text, then checks
what changed against your brief. A repeated phrase can be deliberate.
You can keep it even if the tool flags it.

Clear Prose isn't intended to disguise who wrote a text.

## What it costs

The agent spends tokens on the writing guidance and on rereading the text.
Trying an alternative costs extra tokens. The local measurement itself
doesn't call a model.
A revision can be a little longer than the original. Sometimes the
missing word was the problem.

## How to use

Usually you do nothing. It loads for requests like these:

- "Why does the nightly export fail on the first of the month?"
- "Write the release note for the new search."
- "Revise this paragraph so that a new colleague understands it."

You can also call it by name with `$scoville-clear-prose` or
`/scoville-clear-prose` and the text or the writing task.

### A second pass on a longer explanation

Once you have a draft, you can ask the agent to take another look.

> Keep the draft so I can compare the two versions. Go through it
> paragraph by paragraph. Join sentences only when they’re parts of the
> same thought. Cut a repeated point if it adds nothing. Keep steps
> separate where someone new to the subject needs to follow each one.
> Check the edits against the sources and show me the passages you changed.

### An independent reading on request

For a sensitive message, a deadline or a promise, you can ask another
person to read the draft or request a fresh agent through your host or
Scoville Ask. This is a separate step, only on request. Clear Prose
never sends your draft to a reviewer.

Check for private details first. Share only material approved for that
reader. Give them the draft and what the recipient already knows. Leave
out the chat, private motives and your intended answer. Ask an agent to
read without Skills or tools.

> What did you understand? Who needs to do what by when, if anything?
> What were you promised? What remains open? Which words tell you that?

Compare the answers with what you meant. Fix actual misunderstandings.
After a substantial change, try one more fresh reader. If something
still seems unclear, name the question that remains.

## Install

Only the rhythm check needs Python 3.11 or
later. It uses the standard library. If the writing session has no shell,
the host can run the check locally and return the passage for revision.
Clear Prose needs no network or subagents.

It comes with the suite. Install every Skill from
[the suite's packages](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/packages) - partial
installations aren't supported.

## Configuration

Your agent may start a reply before it loads the Skill. If you want the
chat rules to apply from the first answer and after the host summarizes
a long conversation, ask the agent to add them to your global instructions.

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

Clark, Martin and Mahowald counted several habits that can make English
model output harder to read in [“Why is AI-generated language so hard to
understand?”](https://arxiv.org/abs/2610.29162). The study looked at English.
I also use the ideas in German. The phrase “Claudish to English” comes
from gvzdv's [plugin](https://github.com/gvzdv/claudish-to-english), which
uses a second model to rewrite each answer. I wanted to see how much the
first model could improve its own draft.

In a blind comparison of advice conversations using an earlier version, Claude Opus 4.6, Claude
Opus 5.5 and Claude Fable 5.2 counted fewer of these constructions with
Clear Prose for each of the four models tested. The development notes
give the results for Claude Opus 5.5, Claude Fable 5.2, GPT-6.2 Sol and
GPT-6.2 Astra. These counts don't tell us how much a reader understood.

Read the [instructions the agent follows](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/packages/scoville-clear-prose/scoville-clear-prose/SKILL.md). The
[development notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-clear-prose/development/README.md)
have the test tables and all sources, including the guides by Anthropic and
OpenAI.

Where a writing example includes a Creative Commons excerpt, the source
and license appear with it. That license still applies to the excerpt.
The MIT license below covers the rest of the Skill.

## Developer links

[Source](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-clear-prose) | [Tests](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/development/tests/test_build_suite.py) | [Notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-clear-prose/development/README.md)

## License

MIT. See [LICENSE](LICENSE).
