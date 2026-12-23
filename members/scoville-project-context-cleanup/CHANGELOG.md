# Changelog

## 2026-12-23 - Model recommendation

The README now recommends Claude Opus 5.6 for this Skill.

## 2026-12-15 - Keeping exceptions with their rules

A short example shows how removing a condition can change what an agent does.

## 2026-12-01 - README checked against Clear Prose

The introduction no longer repeats How it works, and Install names the requirement first. The README and its development notes were checked against the rules of Scoville Clear Prose, and the sentences that made a reader go back were rewritten.

## 2026-11-30 - Clearer texts

Some sentences in the README and in recent entries are clearer. The writing rules name GPT-6.1 Sol and later as a target.

## 2026-11-23 - A shorter README

I rewrote the README. It now says what the Skill does, how to call it, what it needs and where it stops, and leaves out how the suite is built. The Skill itself is unchanged. The requirements name `gpt-6.2-sol` instead of `gpt-6.1-sol`.

## 2026-11-23 - The size checker names the process after an interrupted capture

The size checker names the process ID when a capture was interrupted and its cleanup is unconfirmed, as it already did after a timeout. The delivery reference now says what that ID is for: resolve the state of that process before a rerun.

## 2026-11-21 - The size checker works in a Windows sandbox

The size checker gives a complete file its final name by rename on Windows. Codex's Windows sandbox refuses hard links in the project and in a temporary folder a helper creates, so saving a complete output as a file failed there. On Windows, a rename fails when the target name already exists, just as creating the hard link does elsewhere. I checked it inside that sandbox: the file is saved, and a second file under the same name is refused.

## 2026-11-20 - Python is required

The bundled text-size checker now always needs Python 3.11+. The manual no-Python route and its reference file are gone: without a suitable Python the size check stops and says so, as it already did after a helper error. I removed the manual route because a host without Python is rare, an agent following a prose copy of a helper makes mistakes the program does not, and every copy was one more wording of the same rules to keep in step.

## 2026-11-20 - Clearer structure

The rule for creating a named file that is missing, and the reason not to add a second rule file, stand in the table rows they belong to.

## 2026-11-19 - One wording per rule

The rule for the target file stands once, in the table.

## 2026-11-19 - A missing target file

When the user names a file and it is missing, the Skill asks before writing to another file.

## 2026-11-18 - Shorter verification

- Each rule is stated once. The final check asks whether the work does what the Skill requires instead of listing the rules again. Not tested with models yet.

## 2026-11-16 - Owner decisions on three open points

- Cleanup no longer creates a missing `PROJECT_INDEX.md`. Plan creates the index with its profile; until then the context goes into the rule file.

## 2026-11-15 - Rules that contradicted each other

- The body of `PROJECT_INDEX.md` names no active Plan, current item or status; Plan keeps these in its own fields.
- A project rule is written in the language of the file it goes into.
- Shared rules: a reply uses the language of the request, while a record or file you edit keeps the language it is written in. Files saved with `--publish-full` are delivered output, so cleanup leaves them in place. A rule that holds only until something happens states that end in the rule.

## 2026-11-14 - Goodhart corrections

- A rule that holds only until something happens states that end in the rule. This replaces the rule from 2026-11-13, which moved the end condition into the reply and so made a temporary rule permanent.
- Compare the saved diff with the original after a removal, rewording, merge or move, not after a pure addition.
- Shared rules: a final report after a small change no longer loads the writing reference, a test runner's console summary is not machine data, and a complete copy of a reference in context counts as read.

## 2026-11-13 - Review corrections

- Keep a circumstance that will end, such as a pending fix or a deadline, out of a rule; a rule carries only the reason that stays true with it.

## 2026-11-12 - Concrete instructions and release command

- State each rule as a trigger, an action and a result the agent can check itself, and remove statements that reach the same reader twice.
- Reword the shared writing, machine-data, shell and output-delivery rules the same way.

## 2026-11-11 - Size check for placed components and tested models

- Name the minimum model and reasoning effort in the README.

## 2026-11-10 - Leaner instructions and Plan validator fixes

- Link the shared writing, machine-data, shell, output-delivery and Python references directly from SKILL.md, each with its reading condition, instead of chained read-first rules.
- Shorten the shared rules: drop permission disclaimers that have no recorded incident and state scope and reason for the stop rules that remain.
- Reduce output delivery to when the checker is needed, its three calls and how to read a result. Every capture failure now names its next step in the helper's `instruction` field.
- State the reasons behind the placement and extraction rules.

## 2026-10-30 - Source reading and UTF-8 diagnostics

- Clarify direct source reading and producer-owned instruction-design loading while preserving report evaluation.
- Explain retained bytes, child status and unresolved text interpretation after invalid UTF-8.
- Remove redundant layout wording without changing activation or sibling requirements.

## 2026-10-30 - Capture and diagnostic follow-up

- Support complete command capture without a numeric token limit and retain primary failure diagnostics.

## 2026-10-30 - Shared criteria and focused helper fixes

- Preserve complete captured output on publication failure and distinguish command status from capture failure.
- Describe the development cycle and relevant rule-maintenance lessons.

## 2026-10-29 - Shared capture corrections

- Preserve original bytes and explicit failure status on invalid UTF-8 or bounded command timeout, with noninteractive EOF.
- Distinguish required project source text from machine reports without removing necessary context.

## 2026-10-29 - Follow-up corrections

- Load data rules before requesting output and writing rules for disputed conclusions; keep historical evaluation sources out of public exports.

## 2026-10-29

- Consolidate target selection, conflict handling and verification around the existing flow. Reuse authorization covering the edit, preserve external-action safeguards in the rule file, and keep native index fields and lifecycle with Plan.
- Load machine-data, shell and Python guidance only for the operations that need it. Keep text-size helper policy with output delivery.
- Separate technical requirements from model-test evidence. Targeted Codex tests with gpt-6.1-sol / low removed a requested AGENTS.md duplicate while preserving the remaining rules and the provided native index and active Plan. Index-prose edits, extraction, unresolved conflicts, other hosts and installed discovery remain unverified.

## 2026-10-28

- Apply the shared instruction-design criteria when writing project rules. Keep project facts grounded in the user's instructions and inspected sources, and mark proposals and examples clearly.
- Show target selection, conflict stops and record ownership in a compact flow. Extraction still needs an explicit request, and Plan keeps its fields, lifecycle and validation.

## 2026-10-20

- Keep required text complete when choosing how to read it. File size and metadata remain optional, and completed reads need no verification reread.

## 2026-10-19

- Write reports as compact lists of checked scope, results and relevant gaps. Group equivalent outcomes and refer to existing evidence instead of retelling the run.
- Apply one shared evidence rule in user and agent exchanges: defend supported conclusions, correct demonstrated errors, and respect user decisions without treating them as factual proof.

## 2026-10-18

- Reuse known results and request only the scope the next decision needs. Narrow direct tool requests before display when code preprocessing is unavailable.

## 2026-10-15

- Process complete reports in code, including saved captures and failures. Load the rules before data, preserve required original text, and keep parser errors from echoing stored state. Evaluate producer output before display, retain one-time results, and distinguish saved captures from missing output.

## 2026-10-14

- Compare nested report data in code and display only decisive results and necessary diagnostics, including structured state stored in text fields.


- Interpret actual report values through their documented meaning. Allow equivalent wording while preserving exact contracts and unresolved outcomes.
- Process machine reports through code before displaying results. Avoid redundant shared-rule reads and keep check reports focused on decisive evidence.
- Parse machine reports completely and display checked facts and all in-scope deviations. Reuse fully read shared rules across Skills without hiding required inputs.

## 2026-10-13

- Load detailed command capture and full-file delivery only when needed. Keep complete output, failure diagnostics and role permissions.

- Keep saved oversized results out of Git status with `.scoville/temp/.gitignore`;
  existing ignore files and tracked files stay unchanged.
- Send oversized results as a file path only; recipients read the whole file
  without hash checks. Save composed text without a separate verification pass.
- Simplify shared writing rules; command-specific size details now live in the
  shell-command rules.

## 2026-10-12

- Return complete command output directly when it fits; save only oversized
  captures. Verify supplied artifacts once and compare saved native Finals
  directly, avoiding repeated hash checks for unchanged text.

## 2026-10-11

- Read required files completely with an agent-chosen method. Remove the document-reading helper and multipart protocol; keep output capture and result delivery separate.

## 2026-10-10

- Load command capture and large-result delivery only when needed; preserve complete outputs and role permissions.
## 2026-10-01

- Keep agent messages and internal commentary compact. Reference readable source text instead of copying it; preserve required facts and exact controls.
- Keep the full reading procedure in one reference and load host command details when needed. Preserve complete reads and existing permissions.

- Read complete bounded UTF-8 input and capture command output before display while preserving its failure status.
- Preserve complete oversized findings through compaction or a hashed temporary file. Keep the separate manual helper procedure available only without Python.
- Use the host's applicable project rules in general packages, while Codex packages use AGENTS.md alone.
- Place rules in their governing subtree file and allow a project's own rule file
  under inherited workspace rules. Preserve independently needed copies and the
  instructions requiring them.
- Require complete references or a requested extraction. Keep approval requirements
  and external-action prohibitions, with their conditions and exceptions, in the
  rule file. Check every changed file, including extracted references.
- Add requested project-rule and index maintenance with preserved scope,
  safeguards and record ownership.
- Choose a missing rule or index file from the stated project owner and format.
  Keep existing native and foreign index formats, and preserve useful repeated
  rules when cleaning a grown project.
