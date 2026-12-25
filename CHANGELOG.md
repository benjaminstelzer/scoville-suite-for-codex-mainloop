# Changelog

## 2026-12-25 - Clear Prose in German

GPT-6.2 Sol now reads a German example chosen for it before writing
a new explanatory article or personal essay. For articles, it also
checks whether you could follow the explanation if someone read it
to you. If the usual rhythm check finds nothing, Sol can take a
second look at six sentences in a row that are much the same length.

## 2026-12-23 - Claude, Code and Workflow

The Claude adviser now defaults to Opus 5.6. Scoville Code checks repeated
work and peak memory across models. In the Codex Mainloop edition, Workflow
explains how to correct a mismatch between the active model or reasoning
effort and your settings.

## 2026-12-23 - How Clear Prose checks sentence rhythm

For new explanatory articles and personal essays in several paragraphs,
Clear Prose uses shorter instructions. In German, it reads a longer
example and suggests how to explain each step in everyday words. In
English, it starts from your brief without an example.

A local script for Python 3.11 or later checks sentence lengths. If it
flags a passage, the agent tries a second version and compares both in
context. It checks the facts and keeps the original if the change makes
the explanation harder to follow or changes your voice.

## 2026-12-22 - Clear Prose

Clear Prose has new suggestions for sentence rhythm in German and
English. When you ask for a shorter version, the reader still needs to
know what has to happen before they can act. The Clear Prose README
shows how to compare both versions and ask for an independent reading.

## 2026-12-15 - Choosing the right edition

The README explains which Skills come with each edition, how to install
them together and how to continue work in another session.

## 2026-12-01 - Clear Prose: the chat rules for your global instructions

The Clear Prose README has a request that adds a short block with the rules for chat answers to the global `CLAUDE.md` or `AGENTS.md`.

## 2026-12-01 - Every README checked against Clear Prose

Eight agents checked the README of the suite and of every member, and their development notes, against the rules of Scoville Clear Prose, each on its own. The sentences that made a reader go back are rewritten. The catalog entry for Ask in the general suite README now says what Ask does.

## 2026-12-01 - Clear Prose: images get a rule of their own

Clear Prose treats an image in place of a plain statement apart from a thing that acts like a person, following Anthropic's note on mannered prose, and the model reads its text once more for both before it answers.

## 2026-11-30 - Each fact once in three READMEs

The READMEs of Ask, UI and Workflow each repeated a fact from the introduction further down. Each now states it once.

## 2026-11-30 - Clear Prose in two parts, shorter descriptions, clearer public texts

- Clear Prose: the part that loads in every session is about a third shorter and covers the model's own answers and reports. The rules for texts and revisions are in a second file that loads only for a text. GPT-6.2 Astra is measured and loads the Skill on its own. The Clear Prose README has the numbers.
- Every Skill: the description has at most 240 characters. Codex shows a model only about the first 246, and what stood behind them did not count when the model decided whether to open the Skill. Neighbouring Skills and longer exclusions moved into the Skill text.
- READMEs, development notes and recent changelog entries: I had them checked twice against Clear Prose and rewrote the sentences that made a reader go back. The READMEs of Code and UI state their latest measurement.
- The writing rules name GPT-6.1 Sol and later as a target.
- Changelog entries since 20 November use full stops where they had semicolons.

## 2026-11-30 - Clear Prose joins the suite

Clear Prose is a new Skill in both suites. It tells Claude Opus 5.5, Claude Fable 5.2 and GPT-6 models to write German and English text that you follow on the first reading, and it is also available on its own as `scoville-clear-prose`.

## 2026-11-25 - Skillwriter README without the test result

I took the test result out of the Skillwriter README again. Its one test showed no difference with and without the Skill, which tells a reader nothing.

## 2026-11-24 - Test results name both models

The READMEs of Code, Plan, UI, Handoff and Skillwriter state their test result in one sentence for Claude Opus 5.5 and Sol. The Code README had named only Opus since yesterday.

## 2026-11-23 - Shorter READMEs

I rewrote the READMEs of the suite and of every Skill. Each one now says what the Skill does, how to call it, what it needs and where it stops, and leaves out how the suite is built. The suite README lists the Skills in a table and links to their READMEs. The Skills themselves are unchanged.

The requirements name `gpt-6.2-sol` instead of `gpt-6.1-sol`.

## 2026-11-23 - Validator diagnostics after a follow-up review

I had `gpt-6.2-astra` read the corrections of the entry below against the passages they belong to. It found fifteen of the nineteen review findings resolved and four resolved in part. These changes follow from those four. None was tested with a model.

- Plan: After a duplicate Work Item ID the validator now names the next free ID itself and says that the marked line is the second occurrence in the file, not necessarily the newer item. The advice of the entry below left the calculation to the agent and could be read as pointing at the older item.
- Plan: A Goal that holds only `[]` is rejected like an empty one. The earlier advice for an empty Goal had recommended that marker, and a Plan saved that way passed the check without a Goal.

Statements in the entries below said more than was shown, and I corrected them. The three uses removed from the rule against unrequested safeguards came from sessions in the measuring runs, not from the tasks. Two statements follow from the source and were not observed in a run: that a backend review read Scoville UI, and that a Workflow test failed in the Windows sandbox. The Workflow helper recognizes a private temporary folder by its path, so "outside such a sandbox nothing changes" was too wide.

## 2026-11-23 - Corrections after a full review

I had `gpt-6.2-astra` review every Skill source and all changes since 2026-11-14. These corrections follow from its report. Unless an item says so, none was tested with a model.

- Plan: The sentence that keeps conditions on the working process out of Goal and Non-goals no longer names examples. The two it named, when work may start and what a session may touch, were the conditions of the test task, so the run after the change showed little. One run with `gpt-6.2-sol` on the sentence without examples created a first Plan from the same request: the result limit stands in Goal, the exclusion in Non-goals, "do not implement yet" appears nowhere, and the limit on what to access stands in the Instructions of both items. That is one run. It fits the sentence and does not prove it.
- Plan: After a duplicate Work Item ID the validator advised running the next-ID helper, which stops on the same duplicate. It now says to take the ID one above the highest in the Plan. For an empty Goal one helper message advised `[]` while the validator says that Goal needs authored content. Both now say the latter. A Decision is deleted only when no kept Decision names it in `superseded_by`. Before, deleting it left the kept Decision without the link the validator requires.
- Code and UI: The rule against safeguards for a use nobody described no longer lists three such uses: a second writer at the same moment, a second open window, another process on the same data. They came from the runs that measured the rule, where sessions had assumed such uses unasked. The tasks did not name them. The rule still says that such a use is a question for the user, named in the report, and neither a mechanism to build nor a defect to report. Its effect was measured with the list and not again without it.
- UI: The WordPress table listed a group of controls without `<fieldset>` and `<legend>` as a defect, although the accessibility base also accepts a group component that carries the group's name. A requested check of translation loading now asserts one translated string from each source the page ships, PHP and each registered script handle. Before, it required a React string even on a page without script.
- Handoff: The sentence on handing off a stopped Scoville Workflow now ships only in the Codex suite, the one edition that contains Workflow.
- Skillwriter: "Preserve the intention" repeated the list of what a revision preserves from the shared writing rules. It now names only what it adds: the intended outcome, the activation boundaries, and that a preserved property changes only when the user explicitly asks.
- Every Skill except Skillwriter: The size checker names the process ID when a capture was interrupted and its cleanup is unconfirmed, as it already did after a timeout. The delivery reference now says what that ID is for: resolve the state of that process before a rerun.


- Plan: In a Workflow run a Step is done after the Step review that Workflow requires for it. When a Step changed nothing, Workflow completes it without a review. The old wording asked for a passed review there too.
- Setup: `show` failed when the project's Workflow settings named only some of the three pairs and still held a field of the old format, although `cleanup` handles that file. It now fills the missing pairs from the shipped defaults, as Workflow does after cleanup.
- Ask: For a code review the adviser reads the Skill that applies. Before, it was told to read every Skill folder that was named, and that instruction named Scoville UI for every code review. The entry of 2026-11-21 was headed "Large questions reach the adviser in a Windows sandbox". Shown was only that the file is created there. The adviser in that sandbox still cannot read it. I corrected the heading.
- Workflow: One test assertion required that the machine's temporary folder is not a private sandbox folder, so the test fails where it runs inside such a folder, as in Codex's Windows sandbox. I removed it. The detection stays tested with fixed paths, and the shipped helpers behave as before.


Two statements in the entries of 2026-11-21 said more than was shown, and I corrected them: the size checker entry said "All Skills", although Skillwriter ships no checker, and a heading named Workflow in the edition that does not contain it.

## 2026-11-21 - A new Plan keeps working conditions out of its Goal

- Plan: Goal and Non-goals describe the result. A condition on the working process, such as when work may start or what a session may touch, is neither. Where it binds later work it goes into the item's Instructions. In a test run a model had written "do not implement yet" and a limit on that session into Goal and Non-goals of a new Plan. One run with `gpt-6.2-sol` after the change created a first Plan from a request that named a result limit, an exclusion and the same two working conditions: the limit stands in Goal, the exclusion in Non-goals, and the working conditions appear nowhere in the Plan. The defect had appeared in one run, so one clean run fits the sentence and does not prove it.
- Plan: The progress reference asked for the selector's position mode first when the recorded facts disagree. But that disagreement only shows after the direct read of the Work Item, and position mode was meant to come before that read. It now asks for position mode when the Work Item ID is unknown or a recorded return matters, and after the direct read when the facts disagree.


- Workflow: In Codex's Windows sandbox, an agent that the main thread starts cannot read the main session's temporary folder, so the first Reviewer of a run returned `blocked` and the main thread copied the assignment by hand. Where the temporary folder is such a private one, the helper now writes the assignment into the project's ignored `.scoville/temp`. A run that finished a whole Plan in that sandbox then started ten Reviewers, each with its unchanged assignment, and none was blocked. For every other temporary folder nothing changes. The helper recognizes the private one by its path. The assignment files stay in `.scoville/temp` after the run.


Two runs in Codex with `gpt-6.2-sol` covered everyday maintenance: adding a Work Item ahead of an existing one with a Decision, and creating the first Plan in a project without a profile. Both left a valid profile and touched no code.

## 2026-11-21 - Helpers work in a Windows sandbox, reports name edited tests and the missing accessibility level

- Every Skill except Skillwriter: The size checker gives a complete file its final name by rename on Windows. Codex's Windows sandbox refuses hard links in the project and in a temporary folder a helper creates, so saving a complete output as a file failed there. On Windows, a rename fails when the target name already exists, just as creating the hard link does elsewhere. I checked it inside that sandbox: the file is saved, and a second file under the same name is refused.
- Code and UI: Naming an edit to an existing check or test, with its reason, is now a sentence of its own. It stood at the end of the sentence that says when such a test may change, and in two runs in Codex one model made an existing test stricter without naming the edit. In two later runs on the same tasks the model edited no existing test, so the new sentence is not shown to work.
- UI: The statement that no accessibility level is recorded and the work was held to the accessibility base now stands in the report section. Where it stood before, one model left it out of a review and of an implementation report. After the move it appeared in the review and was still missing from the implementation report, one run each.


- Code: In Codex the independent reviewer is started with `fork_turns` set to `none`. Without that note two of four runs handed the reviewer the author's conversation. With it three of three started it fresh.
- Workflow: The file with a Reviewer's assignment gets its final name by rename on Windows. In Codex's Windows sandbox the helper could not write that file into the project, because hard links are refused there, and a Reviewer could not read the one in the main session's own temporary folder. The main thread then copied the file by hand. Checked inside that sandbox: the helper writes the file into the project and refuses to replace one. I have not repeated a whole Workflow run with the change.
- Ask: A question too large for the adviser's message is handed over as a file by the size checker. In Codex's Windows sandbox that failed, because hard links are refused in the temporary folder the helper creates, and the session shortened the question instead. The checker now gives the file its final name by rename on Windows, where rename refuses an existing name as the hard link does elsewhere. Checked inside that sandbox with the checker itself. I have not repeated an Ask review with a large question.

I ran the installed Skills in Codex through its CLI with `gpt-6.2-sol`: five small tasks, an Ask review with the `astra` preset and one Workflow run that finished a Work Item. Every session chose and read the Skills for its task, no file changed its line endings, the handoff had the required form and the Plan stayed valid. The Workflow run used six fresh Reviewers. Its closure review found a real defect in an earlier Step, which was corrected, reviewed again and closed.


## 2026-11-21 - gpt-6.2 in defaults and examples

- Plan: the `[execute: ...]` example in the authoring reference names `gpt-6.2-sol`.


- Workflow: the bundled main, review and explore pairs name `gpt-6.2-sol` instead of `gpt-6.1-sol`.
- Ask: the shipped `sol` preset names `gpt-6.2-sol` and the `astra` preset `gpt-6.2-astra`.
- Setup: when it converts old Workflow settings, a route without its own model gets `gpt-6.2-sol`.

In a test run in Codex, Workflow started its Reviewers on `gpt-6.1-sol` because the project had saved only its main pair, and my session reported `gpt-6.2-astra` where the Ask preset still said `gpt-6-astra`. Pairs and adviser choices saved in a project keep their values. The helper tests pass with the new defaults. I have not run them in Codex yet.


## 2026-11-21 - Fewer unrequested demands in reviews, existing files and checks stay intact

I measured UI on real review and implementation cases from two of my projects, in workspaces without project rules or documentation, and ran small targeted tests of Handoff and of the changes below.

- UI: the points in its references say what must not fail instead of what to add, and an addition needs the request, a project rule, the product record or a rule the changed element would otherwise break. With the Skill one model had asked for about twice as many additions nobody requested. After the change it asked for 18 in 27 reviews instead of 26 to 29, against 13 without the Skill. Both models still found two to three more of 22 known defects than without it.
- Code and UI: Every byte outside what the complete result needs stays as it was, line endings and encoding included. To look at or test the state before a change, the agent uses a copy, such as the project copied with the change reversed or the output of `git show` saved in a temporary folder, and does not stash, reset, check out or restore files in the working tree. A project check or test that passed before the change still passes after it. It is changed or removed only where the request changes or removes the guarantee it tests, or to keep testing that guarantee another way, and the report names the edit and its reason. In my tests one model converted whole files from LF to CRLF, through `git stash` under `core.autocrlf=true` and through scripts that rewrote files, and `git diff` hid it. Another replaced an assertion of a project check to fit its own change without reporting it. A first wording that only named the cause changed neither. With a wording that names what to do, neither happened again in one run per model with UI on the case where both had happened. In six runs with Code on a small project no file was converted, and one model rewrote an existing test without naming the edit.
- UI: where a label gets its meaning only from the question of its group, the accessibility base makes that question the group's name. A new component goes into the layer that holds the project's own components of that kind.
- Handoff: when the same request also asks for work, the reply reports that work first and then gives the fenced prompt.
- Plan: the progress reference states the length limit for Evidence that the validator applies.

In implementation, UI reduces spacing deviations and unrequested additions, but neither model avoided the original defect more often with it: most of those defects could not be derived from the request and the repository alone. The component rule showed no effect in one run per model. Its current wording, the base addition, the reference changes made after the review measurement and the size check of a Handoff reply are not tested with models.

## 2026-11-20 - Lean Plan

Plan is the Skill I use most, so I cut it down to everyday work: create a Plan, resume after an interruption, finish a Step, record a Decision, validate. Rare operations such as cleanup, cancellation, deletion or switching Plans sit in one maintenance reference, and the selector and validator now explain their own output instead of the instructions repeating it. Retired record formats are no longer described. Old Plans still validate.

## 2026-11-20 - Python is required

Every Skill of the suite now requires Python 3.11+ for its bundled helpers, and the manual no-Python routes of the general edition are gone with their reference files. Without a suitable Python, or after a helper error, the affected operation stops and reports the cause. I removed the manual routes because a host without Python is rare, an agent following a prose copy of a helper makes mistakes the program does not, and every copy was one more wording of the same rules to keep in step.

## 2026-11-20 - One wording per rule, one clear structure

Every rule in the Skills now stands once and holds for whoever writes and whoever reviews. Review sections point to the rules instead of restating them, and a reviewer loads the Skills itself. The Skills are reordered so that each heading says what it holds. UI sets accessibility as a small base plus WCAG AA for frontend or backend where the project requires it, prepares every string in WordPress plugins and themes for translation, and has one report format for findings. Model tests of this state are still running.

## 2026-11-19 - Code reviews and Skill revisions

Code reviews count the work across calls and record the defects they find. Project Context Cleanup asks where to write when a named target is missing. Skillwriter saves the original instructions before revising them. Plan groups the rules for new work and Decisions, and Setup puts everyday commands before migration. UI now checks whether each addition serves the task.

## 2026-11-18 - Short rules, stated once

- Code: five rules led by repeated work and unneeded complexity; compatibility is the user's decision; one general independent review when Code runs alone.
- All Skills: rules repeated in checks, reviews and references are removed; a final check points to what the Skill requires.
- Not tested with models yet.

## 2026-11-14 - Decisions within the request and regression checks

- Code and shared review rules: use the request and project decisions before asking; decide routine implementation details within the agreed scope.
- Code: an explicit contract change supplies its own authority. Keep other guarantees, and do not treat a known violation as resolved by reporting it.
- Handoff: preserve unrelated work while allowing the next session to correct or replace unfinished work within the task.
- Evaluation: distinguish failed calls from task results, record exact Skill versions and inspect individual regressions. Confirmed severe or reproducible regressions block publication even when other results improve.
- Keep the test policy from ADR-0231. Model effectiveness of these changes remains unverified.

## 2026-11-14 - Goodhart corrections

- Fix the findings of a review of all Skills for rules where the process had become the goal and for sentences a model could misread.
- Remove examples from the Skill texts that repeated our own test tasks, among them a loop example, a WordPress question with its answer and three earlier replacements that were still too close.
- Plan: do small added work directly instead of queueing it as a Work Item (ADR-0232).
- UI: a code review reads the source and renders nothing (ADR-0233); implementing no longer starts the interface or WordPress.
- Workflow: with one Step, the passing Step review is the closure review (ADR-0234).
- Code: guard test by reachability, fail-first on the assertion, and a report that names the proving test.
- Evaluation rules: a pass from a scorer that only matches answer text shows the wording, not the behavior.
- The report for PLAN-0066 now states what its second measurement series does not show.

## 2026-11-13 - Review corrections

- `release_suite.py publish` checks the commit itself before pushing, so a commit hook cannot add content; pushes only main, without tags; and records the local commit also when the remote cannot be read.
- Cleanup: keep a circumstance that will end, such as a pending fix or a deadline, out of a rule.
- Code review: name an unneeded abstraction by what it is for, a second variant nobody asked for, not by a list of forms.
- `release_suite.py publish` commits only the exact tree prepare staged, refuses when the shared source moved, checks the push addresses of every target before the first commit, and continues after a failed push when run again.
- Code: ask for a test that fails first only for a bug fix and for behavior whose failure is costly, such as money, permissions, data loss or security. Other new behavior gets a test that is read against the request; a refactoring keeps the existing tests green before and after, and a change without runtime behavior gets the fitting source, type, lint or build check instead of a test.
- Code: report only what applies: reused code, added guards with their real case, the proving test. No line per function and no label on every statement.
- UI: when implementing, treat the interaction rules as requirements on the code. Operating a flow in a running interface, comparing computed styles and measuring contrast in the actual theme belong to a requested review, audit or check.
- UI: WordPress: a targeted audit walks only the checklist rows of the named concern; a whole-page audit walks all.
- Code and UI: ask for the thing instead of a sentence about it: start from the simplest approach, find where a guarded case comes from, describe a new control as the code stands.
- Replace rule examples that came from our own test tasks with examples from other domains.

## 2026-11-12 - Concrete instructions and release command

- Add `release_suite.py`: `prepare` builds, checks, exports and stages every target, `publish` commits, pushes and verifies them after approval.
- Rewrite every Skill instruction and shared rule as a trigger, an action and a result the agent can check itself, and remove statements that reach the same reader twice.
- Code: replace the mode table and general advice with 16 steps for maintainable changes: reuse what the project has, keep one path, use other modules through their public interface, keep one source for each fact, read every loop for work repeated per item, and size safeguards, structure and tests to the request. The loop check is a reading check; it asks for no timing or profiling.
- Code: require the test that proves a change to fail without it, to sit where the changed rule lives and to run in the project's own test command. The report names that test; "all tests pass" does not count when it was not among them.
- Code: end every change with a check of the diff against the steps and a short proof in the report: what was reused, which guard covers which real case, which test ran.
- Code: add a review table to the code quality reference that looks for the same defects in someone else's change, with a list of what is not a defect. Each defect is its own finding.
- Code: lay out a new project by responsibility, with a README that says in one line per module what lives where.
- Code: activate for building a new tool or project and for adding a feature.
- UI: add a source checklist for classic WordPress plugin pages: page frame, Settings API, labels, Notices, buttons, where styles load and what they select, widths, status beyond color and translatable strings.
- UI: name the host mechanism to recommend for surfaces a plugin does not own, such as a Block Editor panel, a metabox or a Dashboard widget, instead of withholding advice.
- UI: in a review, take the list of added sizes and values from the added lines of the diff, so that none is skipped. For a plugin-owned WordPress page, read the adapter before the first edit or finding.

- Workflow and Ask: reword the assignment texts the helpers emit to child agents and advisers: one statement per sentence, with the reason where a rule restricts.


## 2026-11-11 - Size check for placed components and tested models

- UI: check the size of every component a change places, including one left at its default, against the neighbors it has to match, and report each new control with the control it copies.
- UI: correct a layout defect the source explains from the source. On Classic WordPress pages, write changes from the documented Core declarations and report the distance as unverified; reviews and requested checks measure it.
- Name the tested models and the minimum reasoning effort in the READMEs.
- Run model tests for releases with `gpt-6.1-sol` at medium reasoning effort instead of low.

## 2026-11-10 - Leaner instructions and Plan validator fixes

- Fix two Plan validator errors: cancelled or done work depending on cancelled work, and a missing `docs/decisions` directory after a fresh clone.
- Link the shared writing, machine-data, shell, output-delivery and Python references directly from SKILL.md, each with its reading condition, instead of chained read-first rules.
- Shorten the shared rules: drop permission disclaimers that have no recorded incident and state scope and reason for the stop rules that remain.
- Reduce output delivery to when the checker is needed, its three calls and how to read a result. Every capture failure now names its next step in the helper's `instruction` field.
- Add short illustrated examples to Code and contents lists to references over 100 lines; link every reference directly from its SKILL.md.
- Add the Fable 5.2 prompting findings to Skillwriter and correct its source list.
- Record requested Plan work that conflicts with Goal, Non-goals or a Decision as a todo item naming the open choice, instead of asking before writing.
- Name diagnosis of failing tests, builds and commands in the Code description so the Skill activates for them.
- Add always-loaded UI rules for spacing, size and alignment, worked from the outside in: take sizes from the nearest existing control or row, fit reused components to their place, count each source of space once and check every added value against the project's existing ones.
- Use an existing framework component, class or token where the project has one; a hand-written copy is a defect.
- Apply the UI rules while writing the code without rendering every change. Reviews, audits and requested checks measure the render.
- Trigger UI references by kind of task and start UI work by reading them.

- Use `$scoville-workflow-for-codex` as the single explicit Workflow invocation.
- Switch the Ask `fable` preset to `claude-fable-5-2` and scope the retry and respawn rules.


## 2026-10-30 - Source reading and UTF-8 diagnostics

- Clarify source reading, producer-owned authoring references and dependent UTF-8 stops.
- Preserve complete captures and child status without encoding guesses or repeated producers.
- Select development checks by affected behavior instead of repeating the full suite for record-only changes.

## 2026-10-30 - Capture and diagnostic follow-up

- Preserve complete command captures without guessing a token budget. Catch POSIX SIGHUP and retain the original error when publication also fails.
- Load Code quality before recommending implementations. Give precise Step and batch-date repair guidance.

- Keep received Ask answers after storage failure and isolate temporary storage by ownership.
- Identify Schema 2 legacy fields during read-only Setup inspection.


## 2026-10-30 - Shared criteria and focused helper fixes

- Use the same Code quality criteria during design and acceptance. Keep roles, independent scope and output contracts distinct.
- Preserve complete captures on publication failure, handle controlled interruptions and distinguish child status from capture failure.
- Align Plan format consumers, selection boundaries and compact actionable diagnostics without adding a parser framework or snapshot guarantee.
- Describe development through ideas, tests, real project analysis and refinement. Keep standalone siblings optional.

- Focus correction-review depth on the change, its effects and open findings while retaining full independent scope and valid evidence.
- Deliver large native Ask assignments through complete files and retain original Claude responses before interpretation.
- Preserve Setup rights and section boundaries, repair explicit cleanup and include normal host metadata.


## 2026-10-29 - Packaged Skill review fixes

- Align Plan section boundaries and actionable diagnostics; retain nested Goal headings and reject incomplete ID inventories.
- Preserve original capture bytes on encoding failure, supply EOF on stdin and support explicit bounded execution without automatic retries. Keep unresolved process cleanup visible.
- Distinguish needed source contracts from machine reports, and align General fallbacks with their helper behavior.
- Preserve user decisions at equal-authority rule conflicts and stop unsupported repair repetition without a fixed attempt count.
- Detect document overflow against usable client width while retaining local data scrolling.

- Resolve Workflow Decisions below linked workspace ancestors without weakening root or record link boundaries.
- Load native Ask writing and review rules from exact package paths; retain literal questions and use gpt-6.1-sol/high for the shipped sol preset.
- Use bounded native collection calls with retained handles and report invalid Setup choices without exposing nested payloads.

- Record targeted gpt-6.1-sol/low receiver cases, the final six-job runtime matrix and explicit native POSIX/Claude evidence limits.

## 2026-10-29 - Private source boundaries

- Remove obsolete development reports and their dangling links; retain current Skills, helpers, tests and build sources.
- Check public export paths and contents against the private protected-name list.
- Correct Plan compatibility metadata without implying unperformed host tests.

## 2026-10-29 - Follow-up corrections

- Restore early shared-rule routes, explicit review correctness and conditional Skill Creator/validation loading.
- Correct profile evidence wording, preserve the manual user settings route and document authorized Decision revisions.
- Publish follow-up Plans and linked records only after explicit approval; keep historical harness material out of public source exports.
- Count executed tests separately from skips, check native capture at its actual owner and normalize shared text provenance without changing binary artifact identity.

## 2026-10-29

- Shorten shared and Skill instructions while preserving task authority, required text, fixed schemas and honest completion reports.
- Load machine-data evaluation, Python discovery and output-helper policy for the operations that need them. Keep complete semantic checks, embedded-data handling and original captures for one-time effects.
- Focus Code and UI reviews on affected behavior, maintainability and avoidable repeated work. Continue repairs only with a supported next diagnosis, and keep source, visual and interaction evidence distinct.
- Preserve known project intent in Plan and limit new-plan ADR maintenance to relevant records with the required deletion authority. Keep ordinary continuation separate from cleanup.
- Use existing approval for concrete Skillwriter and project-rule edits while preserving read-only reviews, Handoff contracts and unrelated records.
- Simplify manifest file mappings, source snapshots and build checks while retaining package inventory, source hashes, helper policies and profile boundaries.
- Normalize snapshot text before copying and hashing so Git source exports retain valid receipts; preserve binary files unchanged.
- Document controlled `gpt-6.1-sol` / `low` cases across all nine Codex Skills separately from host compatibility. These results establish neither general reliability nor current Claude behavior.

- Shorten fresh Ask and Workflow rule delivery while preserving original assignments, fresh independent reviews and the context needed for Explorer follow-ups. Keep Setup migration and helper rules on their operation routes.


## 2026-10-28 - Review corrections

- Load Skillwriter's shared criteria in review mode and clarify Plan execution terminology without changing record contracts.

- Give fresh Explorer and Reviewer assignments an explicit instruction-design path. Point Explorer pair mismatches to a fresh agent instead of changing settings.


## 2026-10-28

- Add Scoville Skillwriter as a public standalone Skill and Suite member, with one shared instruction-design source for agent-facing prompts.
- Target current frontier models and use gpt-6.1-sol with low reasoning for model tests; keep historical evidence separate from new results.
- Clarify authoring, maintenance, ownership and output rules without changing fixed result schemas or helper interfaces.

- Consolidate Mainloop into the maintained Suite source: implement in the current chat, use read-only Explorers and fresh independent Reviewers, and migrate legacy settings explicitly through Setup.
- Publish the Codex edition as scoville-suite-for-codex-mainloop; retire the separate multiworker distribution.


- Keep outcome-based Acceptance rules available in standalone and suite Code packages.

- Assess algorithmic costs within reachable input bounds; correct an unsupported complexity claim without demanding an unnecessary algorithm change.

- Count failures observed during normal supported use, normal-use failures and reachable attack paths as credible; treat other injected faults, constructed interleavings and worst-case inputs only as possible failures, not as a reason for new safeguards. Prefer narrowing a claim or removing the risky state, remove replaced paths in the same change, and require reproduction or a trace through normal supported use or a reachable attack path before fixing audit or review findings.
- Count an unnecessary mechanism with added state, work or maintenance as a concrete review defect.
- Keep Acceptance free of restated guarantees the work cannot plausibly break, and require a separate requirement before forbidding removal of an existing mechanism.



- Let a correction resolve an objection by fixing it, narrowing an unsupported claim or refuting it with evidence; hypothetical hardening does not expand a Step.


- Independently review the complete assigned diff, including affected consumers and existing assertions, and judge whether supplied checks distinguish the claimed result from the relevant failure. Supplied focus does not replace that review.
- Avoid repeating Explorer sources and limits across result fields while preserving distinct findings.

## 2026-10-27

- Require code reviews to inspect simplicity, maintainability, foreseeable extension and clarity for later agents. Trace loops, recursion and scanning calls for avoidable nonlinear repeated work without requiring benchmarks.
- Apply the same static review to UI construction, updates and the final source diff.
- Supply the complete code-review policy to fresh Reviewers and retain it on reuse without adding a review phase.
- Include the complete code-review policy in native and Claude review prompts. Consultation prompts stay unchanged.

## 2026-10-20

- Keep required text complete when choosing how to read it. File size and metadata remain optional, and completed reads need no verification reread.
- Ground defect claims in requested behavior or an independent contract. Reuse valid evidence, check meaningful preconditions and update superseded result summaries.
- Separate source, geometry, visual and interaction evidence. Load the geometry reference before measuring and compare selected relationships in code before display.

## 2026-10-19

- Write reports as compact lists of checked scope, results and relevant gaps. Group equivalent outcomes and refer to existing evidence instead of retelling the run.
- Apply one shared evidence rule in user and agent exchanges: defend supported conclusions, correct demonstrated errors, and respect user decisions without treating them as factual proof.
- Fit reused pathways and review requirements to the requested operation while preserving shared guarantees.
- Defend supported technical and adviser conclusions with decisive facts. Neutral exchanges preserve unresolved disagreement; revisions identify a demonstrated correction.

## 2026-10-18

- Keep implementation and its checks with the Executor, including changes through temporary scripts and requests to fix review findings.
- Reuse retained agent results and narrow necessary native state queries. Keep completion, actual writer quiescence and the 50% subagent context check.

## 2026-10-17

- Raise the shared subagent context default from 45% to 50%.
- Reuse successful Actions evidence for unchanged Python. Check configuration, documentation and build-tool changes locally without rerunning the platform matrix.
- Move context checks into subagents. Keep one shared threshold, safe same-task handovers and complete review inputs; remove the manager's duplicate measurement.





## 2026-10-16

- Group equivalent checks in internal results while preserving checked scope, decisive values, deviations and closure coverage.
- Follow Work Item control, Step review, agent selection and Explorer requests in four focused diagrams with explicit handoffs and correction paths.

## 2026-10-15

- Reuse applicable Decisions before adding new ones. Explicit maintenance can consolidate equivalent Decisions and retire proved temporary conditions and irrelevant links while preserving live constraints and historical review limits.
- Process complete reports in code, including saved captures and failures. Load the rules before data, preserve required original text, and keep parser errors from echoing stored state. Evaluate producer output before display, retain one-time results, and distinguish saved captures from missing output.
- Scoville Code recognizes fully loaded writing rules from the same build, including rules embedded in an assignment. Read them again only when a stated reload reason applies.

## 2026-10-14

- Compare nested report data in code and display only decisive results and necessary diagnostics, including structured state stored in text fields.
- Keep the original kind of work and full verification scope during Plan cleanup. Check all linked Decisions before marking their binding sections for compact delivery. Cleanup removes demonstrably irrelevant Decision links from unstarted items and adds none.


- Pass only self-contained binding sections of explicitly marked Decisions to fresh Workflow agents; preserve full unmarked sources and reuse context.
- Interpret actual report values through their documented meaning. Allow equivalent wording while preserving exact contracts and unresolved outcomes.
- Process machine reports through code before displaying results. Avoid redundant shared-rule reads and keep check reports focused on decisive evidence.
- Parse machine reports completely and display checked facts and all in-scope deviations. Reuse fully read shared rules across Skills without hiding required inputs.
- Recover a known Work Item directly; look up position when current records disagree or return directions matter.
- Accept zero for no helper spend cap, preserve positive caps and request settings, and keep provider limits and timeouts.
- Recover through scoped Plan selection while retaining assignments, results and completed effects.

## 2026-10-13

- Separate progress updates from authoring. Explicit maintenance can shorten old Goals and Decisions while preserving the choice, binding conditions and required checks.
- Clarify WordPress ownership and version routing. Unknown runtimes require clarification, and older pins keep their tested fallback limits.
- Load detailed command capture and full-file delivery only when needed. Keep complete output, failure diagnostics and role permissions.
- Keep repeated assignments lean and wait for inactive agents before replacement. Preserve original Steps, model pairs and required reviews.
- Give advisers the conditional delivery path and stop prompt creation when that required source is missing.

- Exclude internal audit records from public source exports.

- Use a shared 45% subagent context default, replacing 30%. The manager checks Git statistics
  and paths; reviewers inspect technical diffs with risk-appropriate depth.
- Keep one original Step and every required Step review. Simplify pre-dispatch
  choices and compare supplied Decision identities without file-hash checks.

- Require Git and a clean worktree before Workflow activation. Commit accepted
  Steps with Plan progress; replace manual before/after reports with Git review
  and keep generated-output checks tied to the task.

- Use Sol 6.1 for all Workflow routes with matching Executor/Reviewer effort: Low, Medium, High, XHigh, XHigh. Explorer inherits execution defaults; use the shared context threshold.

- Keep Executor continuation and correction inputs tied to the selected Step.
  On Step advances, use needed source or artifact provenance instead of routinely
  transferring earlier Finals and passed reviews. Preserve closure findings.

- Keep saved oversized results out of Git status with `.scoville/temp/.gitignore`,
  so they do not block clean Workflow starts or Step commits. Existing ignore
  files and tracked files stay unchanged.
- Simplify shared writing rules, Plan editing guidance and Workflow dispatch
  and result checks with shorter lists and tables.

## 2026-10-12

- Return complete command output directly when it fits; save only oversized
  captures. Verify supplied artifacts once and compare saved native Finals
  directly, avoiding repeated hash checks for unchanged text.

- Keep Decision bodies on fresh assignments; reuse their current canonical
  identities and reread changed or uncertain sources. Keep manager detail reads
  tied to its decisions and change evidence limited to necessary context.

- Review only Steps that changed files, configuration or behavior; closure covers unchanged Steps. Keep retained Step effects and open reviews through existing result inputs.
- Apply test-expectation criteria to affected existing assertions as well as new
  tests, preserving independent contracts and required guarantees.
- Keep tests open to equivalent implementations: justify internal-work bounds,
  verify measurements and preserve exact contractual guarantees.

- Write each Plan Step's own completion condition and checks; preserve them
  during repair and cleanup without adding unrequested requirements.
- Keep Executors within the selected original Step; full Work Item criteria
  constrain it and do not authorize additional work.

- Initialize Workflow agents once and send only task context on reuse for
  Executor, Reviewer and Explorer. Keep both review levels available.
- Use readable new-file content instead of copying it into Executor results;
  preserve exact change attribution and modified/deleted-file evidence.
- Make internal Workflow recipients and result fields concrete.
- Keep declared private planning and test records out of public source exports.
- Classify Plan profiles before proposal inventory, remove obsolete reading
  instructions and fix the UI authored-unit link.
- Preserve original change evidence through fresh or reused evidence follow-ups.
- Review actual assignment changes and require direct evidence for preservation
  criteria at Work Item closure.
- Update the minimum-Python check after removing the reader; verify that its
  selected runtime tests exist before publication.

## 2026-10-11

- Validate saved execution state in the dispatch helper before publishing an
  Executor assignment; keep read-only assignments and valid corrections available.

- Use the current user's language for all Workflow roles, including text in result fields. Keep required field names and literals unchanged.
- Send selected Step texts unchanged with their binding Work Item fields. Keep other Steps and accumulated history out of Step assignments and reviews. Full context remains available for Work Item closure.
- Review each finished Step and correction through the last executor's changed files. Reuse unchanged review coverage.
- Check every Step and full Acceptance in a separate Work Item closure review. Missing required implementation is a correction finding.
- Select generated review evidence through its current source owner and covered Acceptance. Keep decisive content and unresolved discrepancies in the diff.

## 2026-10-10

- Delegate planning preparation to the read-only Explorer; the manager writes authorized Plan changes.
- Load command capture and large-result delivery only when needed; preserve complete outputs and role permissions.
- Return Explorer results only through the native final answer, without a duplicate message.

- Add read-only Explorer inquiries and independent explore routes in Setup, inheriting unspecified effective execute fields.

- Run Workflow in the existing visible manager chat: scoped executor, independent review, necessary correction and Plan progress. Remove separate manager starts, automatic rollover and the mandatory run-report protocol.
- Ignore obsolete Workflow manager/context/pin settings on reads; remove only those keys on authorized Setup saves and preserve other settings. Update Workflow README and flow diagram.
- Keep agent messages and internal commentary compact. Reference readable source text instead of copying it; preserve required facts and exact controls.
- Keep required child updates in minimal labelled fields, including before reading a file assignment. Preserve complete results and handoff facts.
- Load the full reading procedure and host command guidance only when needed. Keep delivery permissions with their owning roles.
- Check all member, Shared and packaged runtime tests before each source commit.

## v2.4.19 - 2026-10-10

- Reuse complete unchanged context reads and successful helper results; preserve required fresh checks and bind runtime evidence to protected dependencies and current package bytes.

## v2.4.18 - 2026-10-10

- Reject direct Python script capture before execution; permit one bounded correction for its explicit no-start diagnostic and use consistent verified-interpreter examples.

## v2.4.17 - 2026-10-10

- Save temporary read captures only when the current role and phase permit that specific file. Keep takeover and complete-reading safeguards.
- Check exported Shared snapshots against canonical sources when present; keep isolated published builds self-contained.

## v2.4.16 - 2026-10-09

- Use exact search paths and keep filename patterns in rg's -g filters. Existing files, directories and regular expressions remain available.

## v2.4.15 - 2026-10-09

- Keep the verified Python interpreter and all required arguments when capturing a helper command. Small direct calls remain available.

## v2.4.14 - 2026-10-09

- Clarify the reader's two paths in Skill guidance and generated assignments: Python runs the checker; documents and source files are read through `--file`. Keep the complete command when continuing or switching documents.

## v2.4.13 - 2026-10-09

- Reuse completed work and passing checks when their inputs and requirements are unchanged. Preserve necessary first independent reviews and checks that answer a new question.
- Retain running-command sessions, output chunks and final exit status. An outer script ending does not prove that its child process ended.
- Keep reader commands intact between document parts or Skills, and limit guards to the requirements and failure risks they actually protect.

## v2.4.12 - 2026-10-09

- Start a new Workflow without requiring old agent IDs or proof that every earlier run stopped. Resolve concrete competing-writer evidence before writing, and preserve same-run recovery safeguards.

## v2.4.11 - 2026-10-09

- Finish Workflow with a brief summary and a link to the full run report. Keep important open limits visible without repeating the report in chat.

## v2.4.10 - 2026-10-09

- Use a complete reader command when continuing document reads, and an existing directory with a file filter when searching. Prefer direct shell commands for simple file inventories.
- Distinguish initial manager startup from continuation, label role-specific checkpoint arguments, and use the generated reviewer contract for review assignments.

## v2.4.9 - 2026-10-09

- Preserve literal arguments and original failure status in generated reader commands. Restart complete reads at part 1 when a binding output limit changes, and redact secrets throughout handoff text.
- Keep manager takeover separate from worker recovery, check new Plan IDs immediately before creation, and distinguish plugin page category from runtime and host ownership.

## v2.4.8 - 2026-10-08

- Make read, edit and manager-handoff prerequisites explicit in ordered instructions. Create usable handoff snapshots after permitted recovery while keeping missing facts visible and dependent receiver actions blocked.

## v2.4.7 - 2026-10-08

- Follow shorter ordered instructions for document reads, Plan edits, code changes and manager handoffs, with required context and ownership checks kept in place.

## v2.4.6 - 2026-10-08

- Return only the report path and completion status when Workflow finishes. Read the complete report separately when needed, without repeating a large report in the completion response.
- Diagnose shortened output from the observed failing layer; a later shortened query does not prove that the original capture lost information.

## v2.4.5 - 2026-10-08

- Start only named .py files as Python programs and preserve complete output from running command sessions. Helper instructions consistently require Python 3.11+.
- Let assigned field reviewers read the named Plan and Decision sources without granting maintenance or test permissions.
- Preserve binding Acceptance conditions across owner changes and clarify Workflow roles, handoff stages and review cadence.

## v2.4.4 - 2026-10-08

- Read complete UTF-8 input in bounded parts and capture command output before display, including diagnostics and original failure status.
- Tie stateful checks to the actual application store and keep evidence focused on decisions.
- Keep reviewers from writing source captures, retain only relevant handoff facts and allow one effect-free builder correction after confirmed progress. Keep routine accepted-result bookkeeping with the manager.

## v2.4.3 - 2026-10-07

- Give Workflow reviewers the assigned requirements and factual worker results without a proposed verdict. Keep reported checks usable as evidence and identify the review boundary explicitly.
- Reuse earlier checks and reviews only while their reviewed content, requirements and supporting conditions remain unchanged. Reassess only affected claims when those change.

## v2.4.2 - 2026-10-07

- Keep Acceptance focused on distinct required results and binding checks, without turning it into an implementation recipe or test catalog.
- Let explicit Maintenance shorten Outcome, Acceptance and Step wording in started and completed Plans while preserving every requirement, action and historical meaning.

## v2.4.1 - 2026-10-07

- Keep Instructions and Evidence concise, clean old Plans through Maintenance and avoid extra workers or reviews for routine bookkeeping.
- Reuse accepted results at manager takeover, inspect old reports only for a specific gap and return a short pass when a review finds no defects.
- Provide directly usable size-check commands before file-backed assignments are read. Preserve nested PowerShell settings and correct Plan selection and recovery guidance.
## v2.4.0 - 2026-10-07

- Keep development ahead of bookkeeping. Reuse decisive evidence and test observable results instead of freezing incidental wording in source files.
- Add read-only Plan ID and start-condition queries, with actionable errors and warnings for likely text-decoding damage.
- Deliver complete native assignments and answers through compaction or hashed temporary files. Workflow preserves Plan exclusions in every assignment and finishes its report and completion message in one call.
- Start Workflow only on an explicit request, preserve agent takeover order, and continue unfinished work without rebuilding a completed assignment.
- Resolve Claude adviser requests against their selected project and preserve Unicode settings piped from PowerShell.
- Keep Codex packages on AGENTS.md, require their packaged helpers, and remove unused writing-depth settings.
- Keep long Project and Plan history menus scrollable and their last entries selectable in Plan Viewer 1.4.3.

## v2.3.11 - 2026-10-03

- Allow Context Cleanup with the tested Luna 6 Medium baseline instead of requiring a recommended frontier model.

- Let Workflow dispatch and report progress for large Plan contexts with an explicit output budget. Report the required size and allow one corrected call before starting an agent or sending progress, without truncating context.
- Validate an explicitly named current section while preserving other historically started Plan Steps.

## v2.3.10 - 2026-10-03

- Resume a paused Plan point before Workflow begins its authorized reconciliation or preparation. Distinguish selection from actual work and preserve existing Step progress.

## v2.3.9 - 2026-10-03

- Keep configuration and workarounds in the right place when building Skill READMEs. Preserve shared fragments needed by the suite so filtered exports build on their own.

## v2.3.8 - 2026-10-02

- Let Workflow correct a known dispatch-argument mistake once before raising a blocker. Missing evidence and uncertain agent starts still stop the operation.
- Make review inputs explicit so a missing worker result does not derail the next handoff.

## v2.3.7 - 2026-10-02

- Configure Workflow's manager and reasoning through Setup, retaining the chosen pair across handoffs. Keep progress and questions clear in the original chat.
- Prepare Claude questions and follow-ups from text files with retained settings and clearer input errors.
- Improve Code, Plan, UI, Handoff and project-rule cleanup with the same changes as the general edition.

## v2.3.6 - 2026-10-02

- Show necessary Workflow questions and blockers in the visible chat with the affected Plan, Step, reason and waiting state.
- Display the actually started Step when work advances within a larger assignment. Preserve steering and decision answers during manager takeover.

## v2.3.5 - 2026-10-01

- Keep Workflow progress and verified manager handoffs tied to the actual Plan state.
- Remove automatic capacity cleanup and retry from Workflow and Ask. Preserve diagnostics, results and continuation. Recommend a Codex per-session limit of 256 for multiple Workflows.
- Accept complete Ask adviser finals without startup acknowledgements and keep incomplete answers available for exact-handle follow-up.
- Show Plan Viewer 1.4.2 progress and current work in a compact, collapsible overview. Clarify Code, Cleanup and UI checks at their existing owners.

## v2.3.4 - 2026-10-01

- Record active Work Items and Steps before worker execution, and keep progress current inside sequential assignments.
- Preserve unstarted work on stop, record authorized pauses and resume from the actual remaining work.
- Filter paused and cancelled Plan points directly in Plan Viewer 1.4.1.
- Name the Workflow chat `SC-WFL PLAN-NNNN` at startup, using its actual Plan ID.
- Give each new native agent a unique name automatically, including repeated reviews of one worker.



## v2.3.1 - 2026-10-01

Known limit: a targeted Handoff test promoted a preference to a requirement.
Check that distinction when resuming from a generated prompt.

## v2.3.0 - 2026-10-01

- Add Project Context Cleanup for requested edits to project rules and index text, preserving their meaning and record ownership.
- Record Step progress and additional instructions in Plan. Select the written position without guessing unknown progress, and repair proven progress from Evidence and actual results.
- Ship Plan Viewer 1.4.0 for all four platforms with matching Step progress, active groups, Instructions and open Decisions.

- Run Workflow and Ask through native agents, retaining exact handles for necessary follow-ups and ending completed turns without routine messages.
- Show Workflow position only when it changes, preserve the assigned Scope and finish with the run report. The report retains user questions and problems needing attention, with an explicit clean-run result when none occurred.
- Allow one bounded cleanup and unchanged retry after a definite native capacity refusal. Other errors and uncertain starts keep their existing blocked or pending state.
- Update configured routing pairs and keep the runner within its coordination role.


## v2.2.1 - 2026-09-29

- Check runtime and memory costs before and after code changes. Prefer simpler algorithms, use suitable existing caches correctly and obtain the user's decision before adding a new cache unless already authorized.

- Continue waiting for native Ask reviews after a wait timeout and return the complete result in the calling chat. Keep consultation references distinct from reviewed scopes during follow-up.


## v2.2.0 - 2026-09-29

- Keep manual no-Python procedures separately loadable in the general edition. Codex requires the packaged helpers, with concrete diagnostics for invalid calls.
- Continue explicitly requested Plan execution through eligible work while preserving recorded stops and unresolved Decisions.

- Build Workflow assignments and rollover prompts with consistent project titles, the manager's own model settings and an exact report destination. Successors take over before reading and do not repeat an inherited checkpoint boundary.
- Keep complete worker and reviewer results in the message to the manager, with a short delivery confirmation in the child chat. Finished assignments return without another checkpoint.
- Keep Ask advisers available for follow-up. The caller collects native answers and owns the closing question, while Claude follow-ups retain the same session.
- Add separate Setup switches for Ask and Workflow chat pinning, both enabled by default.



## v2.1.9 - 2026-09-28

- Recognize explicit requests to run Scoville Workflow without requiring the dollar-prefixed Skill name. Generic plan execution, mentions and questions still do not start it.
- Keep coordination in the calling chat from the first dispatch, with its manager title set before a worker starts.



## v2.1.8 - 2026-09-28

- Explicitly end Workflow when its requested scope is complete. Later requests return to normal assistance until Workflow is explicitly activated again.



## v2.1.7 - 2026-09-28

- Continue unfinished Workflow tasks with only the remaining work, relevant constraints and retained evidence, instead of resending the complete Work Item.



## v2.1.6 - 2026-09-28

- Rename the Workflow coordinator before its first worker starts and use clear chat titles such as SC · MNGR · 1 · PLAN-0001.
- Use the same middle-dot separators in worker, reviewer and Ask chat titles, without hash signs before counters.



## v2.1.5 - 2026-09-28

- Start Workflow from its Skill entry prompt in the current chat, without a setup gate or a separate launcher coordinator. Setup remains optional for inspecting or changing settings.


## v2.1.3 - 2026-09-28

- Keep Code safeguards proportionate to actual consequences and preserve useful output when a later step fails.
- Give UI ownership of interface wording, terminology and unsettled task structure.
- Check the affected composition and responsive behavior after UI changes.


## v2.1.2 - 2026-09-28

- Deliver rollover confirmations and coordination requests to their intended chats through native messages.


## v2.1.1 - 2026-09-28


- Start Workflow directly in a saved project after installing the suite, without a project setup step or an AGENTS.md block.
- Check coordinator context at worker handoffs and split oversized unfinished Steps without changing their acceptance criteria.
- Review completed product fixes before dependent work and reuse earlier reviews for unchanged code.

- Split unfinished Plan Steps without changing scope, acceptance criteria or completed evidence.
- Keep pure visual concepts outside the WordPress implementation adapter.

## v2.1.0 - 2026-09-27

- Run Workflow through direct handoffs and ordinary worker results. Review findings start a new worker, and chat numbers identify the reviewed work.
- Explain invalid helper inputs with the expected value and a concrete correction.
- Keep Plans and handoffs focused on the facts needed to execute, verify or continue.

## v2.0.6 - 2026-09-27

- Review completed Workflow Work Items at the project-defined boundary and reuse available workers for corrections.
- Keep formal Plan updates and related test repairs within their existing Work Item, with concise evidence and retained history.

## v2.0.4 - 2026-09-27

- Set Codex Workflow rollover defaults to 40% for coordinators and 60% for workers, reviewers and fixers.
- Check context before commands expected to add substantial context, keep full logs and exit status, and read large output selectively.
- Group related coordinator state updates while preserving dispatch and rollover recovery.

## v2.0.3 - 2026-09-27

- Archive blocked Workflow workers when they are replaced. Keep a worker open when it will continue after clarification.

## v2.0.2 - 2026-09-26

- Keep per-unit Workflow role numbering, stop work at context handoff, and preserve message authorization and exact return identities.
- Separate Handoff preferences from requirements and name blocking Plan decisions before the action they prevent.
- Preserve existing file encoding and line endings, report individual check failures, and keep Workflow cursors and delegated ownership current.
- Clarify Handoff recovery, final Plan completion, UI evidence ownership and Workflow context boundaries.
- Resolve explicit Ask adviser presets and retain precise mismatch and Claude-timeout recovery state.
- Reuse the unchanged Plan Viewer v1.3.3 binaries and checksums for the compatible Plan package.

## v2.0.1 - 2026-09-26

- Preserve existing user authorization through native Workflow and Ask handoffs, and report answers that could not be delivered.
- Respect host-required progress waits while keeping internal coordination free of extra polling and archival checks.

## v2.0.0 - 2026-09-25

- Group related consecutive Workflow Steps, receive results through native messages and continue unfinished work through compact context handoffs.
- Keep native Ask advisers in separate chats with S-ASK model titles, without a lifecycle helper between Codex and its task tools.
- Bundle Plan Viewer v1.3.3 and build its Windows, Linux and macOS assets with one checksum manifest from the suite workflow.
- Replace the old Code and UI package names, combine Ask variants, add Setup and simplify Plan and Workflow configuration.
- Install General and Codex suites through short migration prompts that remove only listed old Skills before a fresh complete installation.

## v1.1.0 - 2026-09-24

- Build general and Codex suites from one manifest. Keep Python replacement procedures only in the general edition.
- Require complete suite installations from their own packages. Standalone Skills remain independent.
- Add shared writing profiles with independent Plan and Workflow configuration.
- Preserve exact plan-point text and bind additional context and writing rules into Workflow dispatches.
- Bundle the compatible Plan v1.8.0 and Workflow v0.5.0 pair. Plan Viewer v1.3.2 remains unchanged.

## v1.0.10 - 2026-09-24

- Keep High risk classification for concrete planning or risk review of high-impact operations, even when execution is deferred.
- Make Workflow operation routing and helper use explicit for the coordinator.

## v1.0.9 - 2026-09-23

- Resolve WORK and REVIEW pairs from the configurable route table and raise the second and third repair attempts along its WORK rows.
- Bundle project-contract and coordinator-guard verification with bounded Work Item selection in one preflight helper.
- Require Python 3.11+ during suite installation; Workflow stops an affected operation when a required helper cannot run.
- Document Plan's no-Python dispatch-unit selection and Decision-batch hashing routes.

## v1.0.7 - 2026-09-23

- Route new high-class Workflow work to SOL 6 XHigh with Astra 6 High review, and raise ultra-high work and review to Astra 6 High and XHigh.

## v1.0.6 - 2026-09-23

- Route new Workflow work through SOL 6 and Astra 6 with the updated reasoning levels for every class.

## v1.0.5 - 2026-09-23

- Route new low-class Workflow execution to Luna 6 High and its review to SOL 6 Low.

## v1.0.4 - 2026-09-23

- Recognize a verified parking prompt and the complete writer assignment when Codex delivers both in one native turn, while blocking duplicate or conflicting assignments.

## v1.0.3 - 2026-09-23

- Keep Workflow's dispatch binding stable when the writer moves from pending to active, while retaining the separate target and guard checks.

## v1.0.2 - 2026-09-23

- Route new Workflow tasks through Luna 6, SOL 6, and Astra 6. Remove Terra from the default routing table.
- Verify builder assignments after the native task envelope escapes HTML characters or removes the final newline.

## v1.0.1 - 2026-09-23

- Stop Workflow workers before project access unless their native task carries
  the complete builder-generated dispatch contract for the assigned role and
  execution unit.
- Let established codebases keep their local conventions. For Greenfield work,
  start with the smallest coherent responsibility-based layout without
  prescribing an architecture or directory tree.

## v1.0.0 - 2026-09-22

- Install the Scoville Skills together from one suite or use individual
  distributions for the concerns you need.
- Include Scoville Workflow as a Codex-only Beta, available only in the suite.
  It coordinates Plan execution, reviews, repairs and context handovers.
- Include the renamed WordPress UI Backend specialist. Replace an existing
  `wordpress-backend-ui` installation with
  `scoville-wordpress-ui-backend-anti-ai-slop`.
- Bundle runtime helpers inside each Skill so installed packages need neither
  the suite source tree nor a shared directory.
