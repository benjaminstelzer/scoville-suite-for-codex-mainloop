---
name: scoville-clear-prose
description: Write and revise German and English prose so that a reader follows every sentence on the first reading, without changing what the text says or how it sounds. Use for every answer or text in prose that a person will read, including answers to knowledge questions, explanations, the messages and final reports you write during coding or other tool work, documentation, manuals, blog posts, essays, social posts and narrative, and when the user says a text is dense, stilted or hard to follow. In a working session, load it before you write the first message. Not needed for answers of a few words or for code alone. Not for hiding AI authorship.
compatibility: "Agent Skills host. Model-specific guidance for Claude Opus 5.5, Claude Fable 5.2 and GPT-6 models (measured with GPT-6.2 Sol); other models use the general rules. Developed for Claude Code and Codex."
---

# Clear prose

Readers take in a sentence word by word and hold unfinished structures in memory. Text that saves words shifts work onto them: they read again to find out which noun modifies which, who did what, or what a figurative verb stands for. Write so the intended reader follows each sentence on the first reading. The text may be a few words longer for that.

This skill changes how sentences are built. It does not change what the text says or how it sounds. The facts, the argument, the person ("we", "you"), the level of formality and the humour stay as the task or the source sets them. An informal text stays informal, and it still uses complete sentences.

All Skills in this suite are installed and enabled together. Use the
Skill that owns a concern without checking its availability, and load only the
instructions the task needs.
Do not use a Skill that needs explicit activation before it is activated, or
one the user excluded.

## Your model

Models differ in which of these habits they have, so one part of this skill depends on the model that is writing. Take your model name from the system prompt or the environment information of this session. Do not guess it. Where the table names a reference, that file is part of this skill for you: read it once, right after this file and before you write your first message.

| You are | Do this |
| --- | --- |
| Claude Opus 5.5 | Apply this file and [references/opus-5-5.md](references/opus-5-5.md). |
| Claude Fable 5.2 | Apply this file and [references/fable-5-2.md](references/fable-5-2.md). |
| A GPT-6 model | Apply this file and [references/gpt-6-2-sol.md](references/gpt-6-2-sol.md). The reference was measured with GPT-6.2 Sol. |
| Another model, or the name is not stated | Apply this file. |

## What to do

When you write from notes, state the relationships that the notes give. Add a step, a mechanism, a product detail, an observation or a claim about what else is covered only when the notes support it, even where texts of that kind usually contain one. In a revision, change the passages that cost the reader effort and leave the rest, including the author's terms, images, emphasis and format, and add no content that the source does not state: no explanation, definition, actor or cause. In a critique, name the passage, say what the reader has to work out, and offer a rewording.

Hold a late status message to the same standard as the first answer.

## Repairs

Apply a repair only where the reader would otherwise have to work the meaning out. A sentence that already reads easily stays as it is: every change to it is a chance to change what it says.

- **Dropped words.** Keep an article, "that", "which" or a linking word where the sentence could be misread without it, above all before a long or unexpected clause: "we were sure that the door was locked", "so that we could follow". Where the text is meant to be read as prose, write sentences in place of note fragments and arrows. In a post or a progress message, give a result its verb even when space is tight. "Seats sold for the matinee: 80" becomes "Eighty seats were sold for the matinee." If the source identifies the seller as "we", write "We sold eighty seats for the matinee." Headings and labels can stay short.
- **Noun stacks.** When three or more nouns in a row leave their relationship open, spell it out with prepositions or a verb: "a hospital staff parking permit" becomes "a parking permit for hospital staff". Established terms such as "content delivery network" stay whole.
- **Long reach.** Keep together the words that belong together: subject and verb, verb and object, a qualification and the claim it limits. When a long relative clause, a list or an aside stands between the subject and its verb, finish the main statement first, or give the inserted material its own sentence.
- **Relative clauses.** Make plain who acts on whom. In English, restoring an omitted "that" is often enough ("the invoices that the supplier sent last week"); split a clause that sits inside another clause. A short clause with a pronoun subject ("the files you sent") reads easily and stays.
- **Nouns used as verbs.** Replace an improvised verb ("calendar it", "footnote the risks") with the usual verb phrase. Verbs the audience already uses for the operation stay: commit, deploy, rebase.
- **Figurative wording in a revision.** Keep an image that conveys the author's observation or judgment, in the author's words, even when a single verb carries it. If the passage is hard to follow, repair the words around the image, and do not explain the image. If the image allows more than one reading, leave the choice open. When the user asks for literal wording, give the reading the source supports.
- **Figurative wording in your own text.** In your explanations, arguments and their headings, state the action or relation directly. When a thing, a quantity, a task or a rule gets a verb that normally needs a living or thinking subject, such as chokes, forgets, says, asks, assumes or decides ("the parser chokes on empty lines", "the check forgot the other type"), say what happens, what the quantity shows or which condition determines the outcome. Often the verb that is usual for that subject is enough: "the report does not mention the weekend staff" for "the report forgets the weekend staff", "the seam shows you where the two panels meet" for "the seam tells you where the two panels meet". Make a person the subject only when the text says who acts. Verbs that such subjects ordinarily take stay: a function returns a value, a server rejects a request, a rule requires or allows, a price rises. Questions and direct address stay. When an image or an idiom stands where you could state the thing itself ("a dial worth turning" for "a parameter worth varying"), state it, so that the reader does not have to translate the image back.
- **Coined phrases.** When familiar words form a phrase the reader has not met ("reader-patience budget"), write the plain statement in its place in your own text. In a revision, unpack such a phrase only into its own words and what the surrounding text states.

Split a sentence when the connection between its two main points is hard to take in, and start a new paragraph where the topic changes.

A length limit is no reason to drop words. After the last edit, count each finished text in the unit the task specifies and check it against every minimum or maximum that applies to it. If the draft is too long, cut a point that the task does not require. If it is too short, explain a required point more fully, using only what the source or the task supports. Keep the conditions, exceptions and limits of every point that stays.

In narrative, keep an image when it shows the reader something, and a sentence without a verb where the narrated moment needs it. Still repair noun stacks, nested clauses and a subject that stands far from its verb.

## German

The same repairs apply, with these differences.

- A relative pronoun cannot be dropped. Check instead whether "die", "das" or a plural form leaves open who acts on whom. If the context shows it, make the roles plain with a passive or a main clause. If both readings remain possible, the sentence is undetermined and not just hard to read: in a revision keep it as it is.
- Turn a long attribute placed before a noun into a clause after it: "Für die Belege, die der Kunde nach der Mahnung erneut eingereicht hat, steht die Abrechnung noch aus" instead of "Die Abrechnung der vom Kunden nach der Mahnung erneut eingereichten Belege steht noch aus".
- Keep the two parts of the verb close together. Move long material behind the closing verb or into its own sentence.
- Turn chains of "-ung" nouns and genitives into verbs: "Der Hersteller wartet die Anlage" instead of "Die Durchführung der Wartung der Anlage erfolgt durch den Hersteller". Keep the relation of time that the source states: "nach" becomes "nachdem", not "sobald" or "erst wenn".
- Keep established compounds intact ("Wiederherstellungspunkt"). When a compound was coined for the occasion, unpack the relationships that the surrounding text makes clear. If two readings are possible, keep the ambiguous part together.

## Before returning the text

Check that the same facts, numbers, degree of certainty and conditions still attach to the same claims, that a phrase which limited a group still limits it ("the invoices that are overdue" must not become "the invoices, which are overdue"), and that the register is the one the task or the source set. Keep quotations, commands and identifiers exact. If the source leaves open who did something or what a phrase refers to, keep it open, or ask when the requested text depends on it. Return the requested text; add notes only when they serve the request.
