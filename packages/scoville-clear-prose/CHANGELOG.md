# Changelog

## 2026-12-15 - What to keep in a revision

The README shows why a single word can change the meaning of a sentence
and how to keep the original degree of certainty.

## 2026-12-01 - The chat rules can go into your global instructions

The README has a request that you can give your agent. It adds a short block with the rules for chat answers to `~/.claude/CLAUDE.md` in Claude Code or `~/.codex/AGENTS.md` in Codex. The host loads that file in every session, so the rules hold from the first reply, also when the model would not load the Skill on its own.

## 2026-12-01 - README checked against Clear Prose

What it costs gives the current word counts, How it works says that the model, not the Skill, does the writing, and the measurement names its judging models. The README and its development notes were checked against the rules of Scoville Clear Prose, and the sentences that made a reader go back were rewritten.

## 2026-12-01 - Images get a rule of their own

A thing that acts like a person ("the parser chokes") and an image in place of a plain statement ("this point earns its keep") are now two rules instead of one. The rule for images follows Anthropic's note on mannered prose: where a plain phrase says the same, use it, because the reader otherwise has to translate the image back and the image brings meaning nobody chose. Before it answers, the model now reads its text once more for both.

In essays and advice conversations with Claude Opus 5.5, GPT-6.2 Sol and GPT-6.2 Astra, the judges counted fewer images in four of six cases and about as many constructions in all as before.

## 2026-11-30 - A short core for answers, and a second file for texts

The Skill now has two parts. The part that loads in every session is about a third shorter and is written for the model's own answers and reports: start with the result and the decision it needs from you, explain names and abbreviations from its work, write out "+" and "/" between words, and split a sentence that hangs detail after detail on its statement. The rules for texts and revisions moved to a second file, which the model reads only when you ask for a text. GPT-6.2 Astra is measured now too. The description fits into what Codex shows a model, so Astra loads the Skill on its own.

In a blind check of advice conversations the counted constructions per 100 words fell from 0.40 to 0.13 for Claude Opus 5.5, from 0.53 to 0.22 for Claude Fable 5.2, from 0.17 to 0.09 for GPT-6.2 Sol and from 0.31 to 0.08 for GPT-6.2 Astra. The [development notes](development/README.md) have all tables.

## 2026-11-30 - Part of the Scoville Suite

Clear Prose is now a Scoville Skill named `scoville-clear-prose`. It comes with both suites and is also available on its own. The call by name changes to `$scoville-clear-prose`.

## 2026-11-30 - Images, headings and length

In a revision the Skill is now told to keep an image that carries your judgment and to clear up the wording next to it, and to leave a German compound with two possible readings open. In explanations and essays it also checks headings, and where a tool or a rule "decides" or "speaks" it says what the tool does or what the rule requires. It counts the finished text against the length you asked for, and it is told to add nothing that your notes or your text do not state.

## 2026-11-30 - Stricter rules for revisions

In a revision the Skill now tells the model to leave alone an image that the author chose, and its own examples no longer add a person, a cause or more certainty than the source has. It aims for the length the task asks for, where it used to shorten. Claude Opus 4.6 is treated like any other model.

## 2026-11-29 - GPT-6 models and essays

GPT-6 models now read their own short list of habits, and arguments and essays get an extra check of who acts in each sentence.

## 2026-11-28 - First version

Clear Prose writes and revises German and English text so that a reader follows it on the first reading. It is meant to keep content and tone, and it gives Claude Opus 5.5 and Claude Fable 5.2 each their own short list of habits to check.
