# Changelog

## 2026-12-25 - Where a listener might lose the thread

GPT-6.2 Sol now has its own examples for new German explanatory articles
and personal essays. When reviewing its article, it checks whether you
could follow the explanation if someone read it to you. Sometimes moving
a few words is enough. Sol compares the rhythm before and after the edit.

If the usual check finds nothing in a German article by Sol, the script
can flag a shorter run of similar sentences. Sol uses the same check
when it compares the drafts.

You can calculate a delay. That still doesn't tell you what someone
actually heard. Sol checks that distinction even in the opening paragraph.
If you specify a word count, it counts the words in the finished article.

## 2026-12-23 - A second version of one passage

When you ask for a new explanatory article or personal essay in several
paragraphs, Clear Prose now uses a shorter set of writing instructions.
For German, it reads a longer passage from an article or essay first.
For English, it skips the example.

The German guidance suggests explaining what happens in familiar words
and moving a detail if the reader loses track of the verb. In a personal
essay, it asks the writer to stay close to what they remember.

The agent keeps the first draft. If the local Python script flags a run
of similar sentences, the agent tries a second version of that passage.
It compares sentence lengths in the passage and the whole text, then
checks the wording and facts against your brief. The original can stay.

Only the rhythm check needs Python 3.11 or later. If the writing session
has no shell, the host can run the script and send the passage back for
revision. The script measures sentence lengths. It can't tell you whether
a reader understood the text.

## 2026-12-22 - What has to stay when you shorten a sentence

You can hear from someone without getting the go-ahead. If the reader
has to wait for confirmation, the shorter sentence still needs to say so.

Clear Prose now asks whether a listener can follow a German sentence
all the way to the verb and where the emphasis falls in English. When
you revise a longer text, you can ask for a second pass that keeps the
original for comparison. The README also shows how to ask someone else
to read a draft without telling them what you meant.

The guidance for Claude Opus now covers 5.6. A later minor version can
use earlier writing tips from the same model line when they fit the
text. Procedures tied to an exact model still require that model.

## 2026-12-15 - What to keep in a revision

The README shows why a single word can change the meaning of a sentence
and how to keep the original degree of certainty.

## 2026-12-14 - Choosing the guidance for the active model

Clear Prose now checks which model is answering each request before it
chooses the writing guidance. If the Codex app identifies only the model
family, the agent looks up the model in the current thread’s metadata
without requesting the conversation. If it still cannot identify the
exact model, it skips the advice specific to that model.

## 2026-12-14 - Suggestions for the first draft

When you ask for a new text, Clear Prose now considers what the reader
already knows and what they might ask next. If you supply a case, the
writer can use it to explain how a rule works. GPT-6.2 Sol, GPT-6.3 Astra,
Claude Opus 5.5 and Claude Fable 5.2 each get a separate suggestion for
German and English. The writer can use it when it suits the text and voice.

When the model calculates a result, it checks the numbers against your
source and makes clear what the result refers to. If a conversion would
require guessing, it keeps the original unit.

## 2026-12-14 - Writing examples in German and English

Clear Prose now chooses from 22 writing tasks. For each task it reads a short
note in the requested language. Most notes show a passage from a published
text and explain one choice the writer made. Each excerpt links to its source
and license.

An explanatory article for a magazine gets the full writing guidance. A new
explanatory blog post gets the shorter review. For a blog post based on dense
technical notes, the model starts with what the reader needs to understand
or do. Opus 5.5 also does this for customer emails. GPT-6.3 Astra has extra
guidance on attribution in English summaries of a single source.

## 2026-12-06 - A shorter review for new texts from a brief

When you ask for a new story, review, explanatory blog post or short public post, the model uses the brief to write the first draft. It then reads the whole text as its intended reader, checks it against the brief and sources, and reads any corrected passages in context before sending it.

Revisions, source summaries, critiques, arguments, instructions and the model's own answers still use the full guidance. The finished-text check applies in both cases.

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
