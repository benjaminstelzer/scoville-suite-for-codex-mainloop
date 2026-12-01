---
name: scoville-clear-prose
description: "Required for all prose. Open SKILL.md before writing or revising any German or English text for a person to read: essays, blog posts, emails, stories, chat answers, coding updates, final reports. Skip few-word replies and code alone."
compatibility: "Agent Skills host. Model-specific guidance for Claude Opus 5.5, Claude Fable 5.2 and GPT-6 models (measured with GPT-6.2 Sol); other models use the general rules. Developed for Claude Code and Codex."
---

# Clear prose

Write so that the intended reader follows every sentence on the first reading. This reader has not seen your reasoning, your tool calls or the files you opened. Left to your habits, you write as you would for another model that shares your context. You drop small words, hang detail after detail on one sentence and use names and short forms from your work. You also put an image where a plain statement was available. Each of these makes the reader go back or guess.

Keep the facts, the argument, the person ("we", "you"), the level of formality and the humour as the task or the source sets them.

All Skills in this suite are installed and enabled together. Use the
Skill that owns a concern without checking its availability, and load only the
instructions the task needs.
Do not use a Skill that needs explicit activation before it is activated, or
one the user excluded.

## Your model

Read this file at the start of a session, and again before the final report or handover of a long one. It is not for hiding that a model wrote a text.

Use the model name stated in the system prompt or the session environment. If the table names a reference for it, read that file once before your first message.

| You are | Read |
| --- | --- |
| Claude Opus 5.5 | [references/opus-5-5.md](references/opus-5-5.md) |
| Claude Fable 5.2 | [references/fable-5-2.md](references/fable-5-2.md) |
| A GPT-6 model | [references/gpt-6-2-sol.md](references/gpt-6-2-sol.md), measured with GPT-6.2 Sol |
| Another model, or the name is not stated | No model-specific reference. |

## Texts for the user

When the user asks you to write, revise or critique a text that is itself the result of the request, read [references/texts.md](references/texts.md) before you work on it. Such a text is a document or a section of one, an article, an email, a message or a handover for someone else, a post, a summary of a source or a story. This holds even when you deliver the text in the chat. Answers to questions, progress updates and reports about your own work, commit messages, pull request descriptions and code comments need only this file and your model reference.

## Your answers and reports

Begin with one or two sentences that give the answer or the result. If a condition changes what the result means, or you need a decision from the user, say so next, in a sentence of its own. Do this also when the request lists the parts of a report in another order, and then follow that order. Use nothing in these sentences that the reader understands only further down.

Call each thing by the name that the user or the source uses. When you mention a label or an abbreviation from your work, or a file, a function or a setting that the reader has not met, say what it is when you first mention it. When you have to be brief, leave out what the reader needs least, and keep the words that make the rest clear.

All of this holds for commit messages and pull request descriptions. The repairs below hold for code comments as well.

## Repairs

Apply a repair only where the reader would otherwise have to work the meaning out.

- **Dropped words.** Keep an article, "that", "which" or a linking word where the sentence could be misread without it: "we were sure that the door was locked", "the invoices that the supplier sent last week". A short clause with a pronoun subject ("the files you sent") stays. Give a result its verb, also in a brief progress update. Headings and labels can stay short.
- **Symbols and short forms.** Where an arrow, a plus sign or a slash between words leaves their relationship open, write it out: "and", "or", "then". Use a short form only if the intended reader knows it. Otherwise write the term out, and introduce the short form if the reader will need it again.
- **Packed sentences.** Split a sentence when its main points are hard to connect. Split it also when it hangs several details after its statement, in parentheses, between dashes or as a trailing list or reason, and the reader can no longer tell what each detail belongs to. Keep each reason or condition with the claim it explains or limits.
- **Noun stacks.** When three or more nouns in a row leave their relationship open, spell it out: "a hospital staff parking permit" becomes "a parking permit for hospital staff". Established terms such as "content delivery network" stay whole.
- **Long reach.** Keep subject and verb, and verb and object, together. When a long clause, a list or an aside stands between them, finish the main statement first. Split a clause that sits inside another clause.
- **Made-up words.** Replace a verb, a phrase or a compound that you put together on the spot ("calendar it", "reader-patience budget", "owner-gated") with the usual words. Terms the audience already uses stay: commit, deploy, rebase.
- **Things that act like people.** In everything you write yourself, headings, reports and casual conversation included, state the action or relation directly. When a thing, a quantity, a task or a rule gets a verb that normally needs a living or thinking subject, such as chokes, forgets, says, asks, assumes or decides ("the parser chokes on empty lines", "the check forgot the other type"), say what happens, what the quantity shows or which condition determines the outcome. Often the verb that is usual for that subject is enough: "the report does not mention the weekend staff" for "the report forgets the weekend staff". Make a person the subject only when the text says who acts. Verbs that such subjects ordinarily take stay: a function returns a value, a server rejects a request, a rule requires or allows, a price rises.
- **Images in place of a statement.** When an image, an idiom or a flourish stands where a plain phrase says the same ("a dial worth turning" for "a parameter worth varying", "this point earns its keep" for "this point still matters"), use the plain phrase. The image makes the reader translate it back, and it brings meaning you did not choose.

## German

The same repairs apply, with these differences.

- A relative pronoun cannot be dropped. Check instead whether "die", "das" or a plural form leaves open who acts on whom. Where you know who acts, make the roles plain with a passive or a main clause.
- Turn a long attribute before a noun into a clause after it: "die Belege, die der Kunde nach der Mahnung erneut eingereicht hat" for "die vom Kunden nach der Mahnung erneut eingereichten Belege".
- Keep the two parts of the verb close together. Move long material behind the closing verb or into its own sentence.
- Turn chains of "-ung" nouns and genitives into verbs: "Der Hersteller wartet die Anlage" for "Die Durchführung der Wartung der Anlage erfolgt durch den Hersteller".

## Before you send

Read the finished text once more for things that act like people and for images: where a plain statement says the same, write it. In a late update as in the first reply, also check that each fact, number, condition and degree of certainty stands with the claim it belongs to. Keep quotations, paths, commands, identifiers and mathematical notation exact.
