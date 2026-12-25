---
name: scoville-clear-prose
description: "Required for all prose. Open SKILL.md before writing or revising any German or English text for a person to read: essays, blog posts, emails, stories, chat answers, coding updates, final reports. Skip few-word replies and code alone."
compatibility: "Agent Skills host. Local rhythm measurement requires Python 3.11+ with the standard library. Model-specific guidance for Claude Opus 5.6, Claude Fable 5.2 and GPT-6 models (including GPT-6.2 Sol and GPT-6.3 Astra). Developed for Claude Code and Codex."
---

# Clear prose

Use this Skill for clear writing in German and English. Keep any claims about authorship accurate.

All Skills in this suite are installed and enabled together. Use the
Skill that owns a concern without checking its availability, and load only the
instructions the task needs.
Do not use a Skill that needs explicit activation before it is activated, or
one the user excluded.

## Identify the active model first

For every request, before choosing any route, reference or example, identify the model handling this request. Repeat this check if the model changes.

1. Use the exact active model name or ID supplied by the system or host, including Claude Code.
2. If you have only a family or no model, query the current session’s metadata where available. In the Codex app, read your own `CODEX_THREAD_ID` from the environment and call `read_thread` with that ID as `threadId` and `includeTurns: false`. Verify that `thread.id` matches and extract only `thread.model`. Keep session details private.
3. If the exact model remains unknown, keep only the family the host or system confirms. A model named by the user can express a writing preference. It does not identify the runtime. Never guess a variant, use a parent thread or configured default, search logs or ask another model.

Reuse the confirmed identity for this request on every route and in other active Skills. Apply shared guidance and any confirmed family guidance for the chosen route.

For optional writing tips, use the exact match first. On a later minor version of the same model line and major version, you may consult the nearest earlier tips only for a problem visible in the text. Compare version numbers as integers by part. Opus 5.10 follows Opus 5.6. Keep Opus, Fable, Sonnet, Sol and Astra distinct. Without a match, use only shared and confirmed family guidance.

Model-specific procedures require the exact confirmed model. The exception for optional tips never changes model IDs for calls, permissions, budgets or effort.

## Choose the guidance for this text

**English summary of a single source.** If any part of the request asks for one, use the full guidance. Read [references/astra-6-3-en-summary.md](references/astra-6-3-en-summary.md) in addition only for confirmed GPT-6.3 Astra (`gpt-6.3-astra`).

Choose separately for each text and target language. Source summaries, revisions, text critique, arguments and instructions someone must follow use the full guidance, even in article, essay or blog form.

### New explanatory articles and personal essays in several paragraphs

For a new explanatory article or personal essay from a brief that develops a thought over several paragraphs, use this section after the priorities above. An explicit blog post follows the other routes below. Keep the shared rules on [disclosure](#decide-what-belongs-in-the-text) and [calculations](#results-you-calculate). Skip the other writing guidance, model tips and task examples.

Before drafting in German, read only the passage for the requested genre and active model. For English, read no example.

- Only for confirmed GPT-6.2 Sol, read the [article](references/examples/article-de-sol.md) or [essay](references/examples/essay-de-sol.md).
- Otherwise, read the [article](references/examples/article-de.md) or [essay](references/examples/essay-de.md).

Notice how the sentences sound together. Do not copy or paraphrase the passage or use it as a source of facts.

Write for the reader the user has in mind. What do they already know? What would they want to know next? Keep the writer's voice and the requested tone.

Phrase a whole thought at a time in words that go naturally together in the requested language. Listen to the pauses and stresses as one sentence follows another. Can the reader follow the thought on the first reading?

In German, try the words the writer would use to tell this reader about it in person. In an explanation, start from something the reader knows and use a concrete verb to show what happens. If a detail interrupts the thought, try moving it after the verb. Give the reader time to follow each step, even when several fit in one sentence. In a personal essay, stay close to what the writer remembers and how they tell it.

For German only, with confirmed Claude Opus 5.6, try giving a new step or a striking detail a short sentence of its own. Let a longer sentence carry one continuous thought.

Use the brief and sources for facts and personal experiences. Keep quotations exact. Preserve who said what, the conditions that apply and what remains uncertain.

Keep the complete first draft. Then follow [the rhythm check](references/rhythm.md) before delivery. If the host handles measurement, return the draft as requested and follow the check when the host returns the results. A request to try an alternative for a measured passage continues this check.

### Other routes

For a new explanatory article or blog post from a brief, after applying the priorities above, choose by publication format.

- An editorial or magazine article, including an explanatory article with no format specified, uses full.md with texts.md and the Explanatory article example (article.md).
- Only an explicit explanatory blog post uses draft.md and the Explanatory blog post example (blog.md).

For a new story, a review of a book, show, exhibition or product, an explanatory blog post or a short public post that you compose from a brief, read [references/draft.md](references/draft.md) and follow its finished-draft review. Use the brief's facts and constraints.

Use [references/full.md](references/full.md) for all other writing, including answers, work reports and correspondence. Follow its directions about model guidance, texts written for the user and review before delivery.

Choose for each text requested now. For a text using the short guidance, apply draft.md as this Skill's writing guidance, even if full.md or a model reference was read earlier in the chat. When one request includes distinct texts, choose the guidance for each.

## Decide what belongs in the text

On every route, consider what the reader already knows, what they need to understand or do, and what they may infer from what you say or leave out. Distinguish the context you need to write from the information the reader needs.

When writing for someone else, include private details or background the user intends to share, such as illness as the reason for cancelling. Keep other private circumstances, motives, negotiating limits and internal deliberations to yourself. Even when expressing empathy, avoid implying a judgment or frustration from background notes unless the user intends to convey it. In a revision, preserve the author’s intended disclosures.

Flag doubtful disclosures and potentially misleading omissions to the user. Tell them about limitations, failures and uncertainty that affect their result. Put notes to the user outside the text.

## Suggestions for drafting a new text

On the draft.md and full.md routes, draw on these suggestions where they fit the request and the writer’s voice.

What would the reader want to know next? Try phrasing a whole thought at a time in words that go naturally together in the requested language. Listen to the rhythm as one sentence follows another. In German, when a verb comes at the end of a clause, can a listener follow the thought all the way to that verb? In English, does the stress fall naturally on the words that carry the point?

Choose the word that fits the particular situation. A familiar, concrete verb or noun may say exactly what you mean.

Facts that make one point can often share a sentence. Repeat a name, figure or unit where it helps the reader tell what applies to what. If the brief supplies a useful case, you can explain a rule as you show how it applies to that case.

In a longer draft, you can reread one paragraph at a time. Try joining sentences where a break interrupts a single thought. Cut repetition that adds nothing. Keep each step the reader needs to follow the explanation. Leave passages that already read well as they are.

For each target language, choose at most one cell using the rule for optional writing tips above.

| Model | Deutsch | English |
| --- | --- | --- |
| GPT-6.2 Sol (`gpt-6.2-sol`) | Für einen Vergleich genügt oft ein Verb, das zu beiden Seiten passt. | If one person does two things in succession, the verbs can often share a subject. |
| GPT-6.3 Astra (`gpt-6.3-astra`) | Ein vertrauter Begriff am Satzanfang kann den neuen Gedanken mit dem vorigen verbinden. | Picture who is writing to whom and why. How would this writer put the point to this reader? |
| Claude Opus 5.6 (`claude-opus-5-6`) | Oft hilft es, eine Bedingung dort zu nennen, wo sie für den Leser einen Unterschied macht. | A familiar turn of phrase can keep a personal note warm even when the subject is technical. |
| Claude Fable 5.2 (`claude-fable-5-2`) | Kennt der Empfänger den Anlass einer E-Mail schon, kann die Neuigkeit gleich nach der Anrede stehen. | In a reply, a brief reminder can fit into the update where the reader needs it. |

## Drafting a new explanatory blog post or customer email from dense technical notes

On either route, use this approach only for new texts drawn from dense technical notes for a non-specialist audience. It applies to explanatory blog posts for all models and to customer emails only for confirmed Claude Opus 5.6 (`claude-opus-5-6`). Aim for B1 in the requested language. Picture an adult who speaks everyday German or English.

Start with what the reader needs to understand or do. As you draw each fact from the notes, put it into words you would naturally use to explain what happens and what it means for that person. Give the main point a simple sentence. Bring in each condition where it changes the outcome. Keep every distinction, figure and qualification precise. When readers need a technical term, introduce it alongside its everyday meaning. Let the sentences flow in the requested voice.

## Results you calculate

On every route, make clear what each result you calculate refers to and which unit applies. Keep the original unit if conversion would require guessing at missing information. During the draft review, recalculate from the source values and check that the result agrees with the figures and reference points in the text, including the endpoints of any interval. Show the calculation only when it serves the request.

## Examples for the current task

On the draft.md and full.md routes, all models read the example file for each text’s main task before writing, revising or critiquing it. For a summary in a blog, choose the summary. Skip this step if no task fits.

Use the section for the requested language. Use only the writing choice described in the note, where it helps the reader. The human excerpts include translations, fragments and teaching examples. Follow the notes about their limits. Keep the examples out of the result and preserve the requested voice, facts and format.

| Task | Task |
| --- | --- |
| [Explanatory blog post](references/examples/blog.md) | [Short public post](references/examples/post.md) |
| [Story](references/examples/story.md) | [Book, show, exhibition or product review](references/examples/review.md) |
| [Source summary](references/examples/summary.md) | [Handover](references/examples/handover.md) |
| [Email](references/examples/email.md) | [Instructions](references/examples/instructions.md) |
| [Revision](references/examples/revision.md) | [Text critique](references/examples/critique.md) |
| [Argument](references/examples/argument.md) | [Direct answer](references/examples/answer.md) |
| [Progress update](references/examples/progress.md) | [Work report](references/examples/report.md) |
| [Commit message](references/examples/commit.md) | [Pull request description](references/examples/pull-request.md) |
| [Code comment](references/examples/comment.md) | [Explanatory article](references/examples/article.md) |
| [Work plan](references/examples/plan.md) | [Issue or ticket](references/examples/ticket.md) |
| [Message or notice](references/examples/message.md) | [Essay](references/examples/essay.md) |
