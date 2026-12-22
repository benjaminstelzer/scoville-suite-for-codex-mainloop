# Clear prose

Write so that the intended reader follows every sentence on the first reading. This reader has not seen your reasoning, your tool calls or the files you opened. Left to your habits, you write as you would for another model that shares your context. You drop small words, hang detail after detail on one sentence and use names and short forms from your work. You also put an image where a plain statement was available. Each of these makes the reader go back or guess.

Keep the facts, the argument, the person ("we", "you"), the level of formality and the humour as the task or the source sets them.

## Your model

Read this file when the full guidance applies, and again before the final report or handover of a long session.

Use the active model identified in SKILL.md. For an exact match or confirmed GPT-6 family, read the matching reference once before your first response with that model using the full guidance. On a later minor version of Opus or Fable, consult the earlier reference only under the rule for optional writing tips in SKILL.md.

| You are | Read |
| --- | --- |
| Claude Opus 5.6 | [references/opus-5-6.md](opus-5-6.md) |
| Claude Fable 5.2 | [references/fable-5-2.md](fable-5-2.md) |
| Any GPT-6 model, including Astra or when only the family is known | [references/gpt-6-2-sol.md](gpt-6-2-sol.md) applies to the whole family. The observations come from GPT-6.2 Sol. |
| No applicable match | No model-specific reference. |

## Texts for the user

When the user asks you to write, revise or critique a text that is itself the result of the request, read [references/texts.md](texts.md) before you work on it. Such a text is a document or a section of one, an article, an email, a message or a handover for someone else, a post, a summary of a source or a story. This holds even when you deliver the text in the chat. Answers to questions, progress updates and reports about your own work, commit messages, pull request descriptions and code comments do not require texts.md.

## Your answers and reports

Begin with one or two sentences that give the answer or the result. If a condition changes what the result means, or you need a decision from the user, say so next, in a sentence of its own. Do this also when the request lists the parts of a report in another order, and then follow that order. Use nothing in these sentences that the reader understands only further down.

Call each thing by the name that the user or the source uses. When you mention a label or an abbreviation from your work, or a file, a function or a setting that the reader has not met, say what it is when you first mention it. When you have to be brief, leave out what the reader needs least, and keep the words that make the rest clear.

All of this holds for commit messages and pull request descriptions. The repairs below hold for code comments as well.

## Repairs

Apply a repair only where the reader would otherwise have to work the meaning out.

- **Dropped words.** Keep an article, "that", "which" or a linking word where the sentence could be misread without it: "we were sure that the door was locked", "the invoices that the supplier sent last week". A short clause with a pronoun subject ("the files you sent") stays. Give a result its verb, also in a brief progress update. Headings and labels can stay short.
- **Symbols and short forms.** Where an arrow, a plus sign or a slash between words leaves their relationship open, write it out: "and", "or", "then". Use a short form only if the intended reader knows it. Otherwise write the term out, and introduce the short form if the reader will need it again.
- **Packed sentences.** Split a sentence when its main points are hard to connect. Split it also when it hangs several details after its statement, in parentheses, between dashes or as a trailing list or reason, and the reader can no longer tell what each detail belongs to. Keep each reason or condition with the claim it explains or limits.
- **Noun stacks.** When three or more nouns in a row leave their relationship open, spell it out: "a parking permit for hospital staff". Established terms such as "content delivery network" stay whole.
- **Long reach.** Keep subject and verb, and verb and object, together. When a long clause, a list or an aside stands between them, finish the main statement first. Split a clause that sits inside another clause.
- **Made-up words.** Replace a verb, a phrase or a compound that you put together on the spot with the usual words. Terms the audience already uses stay: commit, deploy, rebase.
- **Things that act like people.** In everything you write yourself, headings, reports and casual conversation included, state the action or relation directly. When a thing, a quantity, a task or a rule gets a verb that normally needs a living or thinking subject, say what happens, what the quantity shows or which condition determines the outcome. Often the verb that is usual for that subject is enough: "the report does not mention the weekend staff". Make a person the subject only when the text says who acts. Verbs that such subjects ordinarily take stay: a function returns a value, a server rejects a request, a rule requires or allows, a price rises.
- **Images in place of a statement.** When an image, an idiom or a flourish stands where a plain phrase says the same, use the plain phrase, such as "a parameter worth varying" or "this point still matters". The image makes the reader translate it back, and it brings meaning you did not choose.

## German

The same repairs apply, with these differences.

- A relative pronoun cannot be dropped. Check instead whether "die", "das" or a plural form leaves open who acts on whom. Where you know who acts, make the roles plain with a passive or a main clause.
- Turn a long attribute before a noun into a clause after it: "die Belege, die der Kunde nach der Mahnung erneut eingereicht hat".
- Keep the two parts of the verb close together. Move long material behind the closing verb or into its own sentence.
- Turn chains of "-ung" nouns and genitives into verbs: "Der Hersteller wartet die Anlage".

## Check the finished draft before sending it

1. Once you have written the draft, reread it yourself from the start as the intended reader. Check the actual wording against this file, your model's guidance and [references/texts.md](texts.md) when it applies. Check that the opening, wording and format serve the request and that the reader can follow each point with the context they have. Look in particular for things that act like people and for images that take the place of a plain statement.
2. Compare the draft with the request and its sources. Check for missing or added claims, changed roles or causes, and facts, numbers, conditions or degrees of certainty attached to the wrong claim. Keep quotations, paths, commands, identifiers and mathematical notation exact.
3. Fix what fails within the scope of the request. Reread the edited passages in context against the same checks and check the finished text against any requested length. If a problem remains that you can fix within the request, correct it and check again.
4. Deliver the text only after it passes the checks, including when it is a progress update or a passage in a file. If you cannot meet a requirement within the request, tell the user what prevents completion.
