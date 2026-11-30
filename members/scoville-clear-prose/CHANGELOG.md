# Changelog

## 2026-11-30 - Part of the Scoville Suite

Clear Prose is now a Scoville Skill named `scoville-clear-prose`. It comes with both suites and is also available on its own. The call by name changes to `$scoville-clear-prose`.

## 2026-11-30 - Images, headings and length

In a revision the Skill is now told to keep an image that carries your judgment and to clear up the wording next to it, and to leave a German compound with two possible readings open. In explanations and essays it also checks headings, and where a tool or a rule "decides" or "speaks" it says what the tool does or what the rule requires. It counts the finished text against the length you asked for, and it is told to add nothing that your notes or your text do not state. In a blind check with three runs the counted constructions per text fell from 2.3 to 1.0 for Claude Opus 5.5, from 2.6 to 0.6 for Claude Fable 5.2 and from 0.9 to 0.6 for GPT-6.2 Sol.

## 2026-11-30 - Stricter rules for revisions

In a revision the Skill now tells the model to leave alone an image that the author chose, and its own examples no longer add a person, a cause or more certainty than the source has. It aims for the length the task asks for, where it used to shorten. Claude Opus 4.6 is treated like any other model. In a blind check with three runs, Claude Opus 5.5, Claude Fable 5.2 and GPT-6.2 Sol each returned the six control sentences unchanged in all three runs with the Skill, 18 of 18, against 15, 15 and 16 of 18 without it.

## 2026-11-29 - GPT-6 models and essays

GPT-6 models now read their own short list of habits, and arguments and essays get an extra check of who acts in each sentence. In blind checks of essays on two topics, the flagged constructions per essay fell from 3.3 to 1.6 for Claude Opus 5.5, from 3.0 to 2.1 for Claude Fable 5.2 and from 1.2 to 0.8 for GPT-6.2 Sol.

## 2026-11-28 - First version

Clear Prose writes and revises German and English text so that a reader follows it on the first reading. It is meant to keep content and tone, and it gives Claude Opus 5.5 and Claude Fable 5.2 each their own short list of habits to check.
