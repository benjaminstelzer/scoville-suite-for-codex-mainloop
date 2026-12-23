# Changelog

## 2026-12-23 - When the active model differs from your settings

If the model or reasoning effort differs from your settings, Workflow
shows both values and explains what to change before work continues.

## 2026-12-15 - Starting a run and reviewing the result

The README explains how to start or resume a run and when a second
Reviewer checks the complete Work Item.

## 2026-12-01 - README checked against Clear Prose

The flowchart describes what Workflow does, and it shows the closing review only for a Work Item with more than one Step. The README and its development notes were checked against the rules of Scoville Clear Prose, and the sentences that made a reader go back were rewritten.

## 2026-11-30 - Each fact once in the README

The README said twice where Workflow comes from and how the reviews run. It now says it once, where you look for it.

## 2026-11-30 - Clearer texts

Some sentences in the README, the development notes and recent entries are clearer. The writing rules name GPT-6.1 Sol and later as a target.

## 2026-11-23 - A shorter README

I rewrote the README. It now says what the Skill does, how to call it, what it needs and where it stops, and leaves out how the suite is built. The Skill itself is unchanged. One diagram shows the run. The three detail diagrams are gone, and the procedure they showed is in the Skill and its references. The introduction now explains the name.

## 2026-11-23 - A test independent of the machine's temporary folder

One test assertion required that the machine's temporary folder is not a private sandbox folder, so the test fails where it runs inside such a folder, as in Codex's Windows sandbox. I removed it. The detection stays tested with fixed paths, and the shipped helpers behave as before.

The size checker names the process ID when a capture was interrupted and its cleanup is unconfirmed, as it already did after a timeout. The delivery reference now says what that ID is for: resolve the state of that process before a rerun.

## 2026-11-21 - Reviewers can read their assignment in a Windows sandbox

In Codex's Windows sandbox, an agent that the main thread starts cannot read the main session's temporary folder, so the first Reviewer of a run returned `blocked` and the main thread copied the assignment by hand. Where the temporary folder is such a private one, the helper now writes the assignment into the project's ignored `.scoville/temp`. A run that finished a whole Plan in that sandbox then started ten Reviewers, each with its unchanged assignment, and none was blocked. For every other temporary folder nothing changes. The helper recognizes the private one by its path. The assignment files stay in `.scoville/temp` after the run.

## 2026-11-21 - Reviewer assignments can be written in a Windows sandbox

The file with a Reviewer's assignment gets its final name by rename on Windows. In Codex's Windows sandbox the helper could not write that file into the project, because hard links are refused there, and a Reviewer could not read the one in the main session's own temporary folder. The main thread then copied the file by hand. Checked inside that sandbox: the helper writes the file into the project and refuses to replace one. I have not repeated a whole Workflow run with the change.

The size checker gives a complete file its final name by rename on Windows. Codex's Windows sandbox refuses hard links in the project and in a temporary folder a helper creates, so saving a complete output as a file failed there. On Windows, a rename fails when the target name already exists, just as creating the hard link does elsewhere. I checked it inside that sandbox: the file is saved, and a second file under the same name is refused.

## 2026-11-21 - Default pairs use gpt-6.2-sol

The bundled main, review and explore pairs name `gpt-6.2-sol` instead of `gpt-6.1-sol`. In a test run in Codex, Workflow started its Reviewers on the older model because the project had saved only its main pair. Pairs saved in a project keep their values. The helper tests pass with the new defaults. I have not run them in Codex yet.

## 2026-11-20 - Lean Plan

The operations reference no longer points to Plan's rules for Work Items without Steps or mentions the retired `Next action` field, and it names Plan's section "When work needs a Plan record" for added work. Not tested with models yet.

## 2026-11-20 - Python is required

The runtime helper rule now has the same wording as in every Skill of the suite: helpers need Python 3.11+, and without it, or after a helper error, the affected operation stops and reports the cause. Behavior does not change here. The general edition dropped its manual no-Python routes, so one wording now serves both editions.

## 2026-11-19 - One wording per rule

- A fresh Reviewer is told to review with Scoville Code, and with Scoville UI for interfaces, and loads them itself. The helper no longer embeds the code rules in the assignment and no longer carries review rules of its own, so the Reviewer checks against exactly what the author had to follow. Workflow no longer packages a copy of the code rules. Not tried under Codex yet.
- Sentences that repeated the diagram, operations or the shared references are removed.

## 2026-11-19 - Code review findings

The shared code criteria count work across calls. Reviewers go through the questions in order and report the defects they find.

## 2026-11-18 - Repeated closure and dispatch sentences removed

- Each rule is stated once. The final check asks whether the work does what the Skill requires instead of listing the rules again. Not tested with models yet.

## 2026-11-16 - Reviewers answer two questions first

- Shared review rules: a reviewer answers the questions on reloaded values and on state across a change first, by file and line. A missing line is a finding; a comment or an argument is not such a line.
- The Step review is the one independent review of a change; the main thread starts no reviewer of its own on top of it.

## 2026-11-16 - Holder of assigned state

- Shared code rules: the rule on assigned state names its holder, an element, list or record whose content the new path changes, also when the item the state points to stays untouched.

## 2026-11-16 - Assigned state is set again; a named bound for few items

- Shared code rules: where the old path assigned a selection, a value, the focus or a flag, the new path sets the same value after each of its steps. The author no longer has to judge whether that state can change.
- Shared code rules: a query, request, read or parse per item stays only where code, the contract or a project rule that the author names bounds the real callers to a few items.

## 2026-11-16 - Owner decisions on three open points

- Workflow has no model choice per Step. The configured main pair applies to every Step; a Step annotation that differs does not apply and is replaced through Plan.
- Saved pairs change between runs, through Setup. The helper's message on a differing annotation no longer offers to save a new pair within a run.
- Shared code rules: the question about a value that is loaded again also covers loads inside the helpers the path calls.

## 2026-11-15 - Rules that contradicted each other

- Invoking Workflow authorizes the commits of accepted Steps, of the run's Plan records and of small added work done between Steps.
- A Step stays in progress until its review has passed; only then is it marked done and committed.
- Shared rules: a reply uses the language of the request, while a record or file you edit keeps the language it is written in. Files saved with `--publish-full` are delivered output, so cleanup leaves them in place. A rule that holds only until something happens states that end in the rule.

## 2026-11-14 - Resolve implementation choices within the Step

- Shared code-quality rules use the request, project decisions and conventions before asking about an unresolved material choice. Keep independent work moving within the authorized Step; reviewer permissions remain unchanged.

## 2026-11-14 - Goodhart corrections

- A Work Item with one Step needs no separate closure review when its passing Step review checked the full Acceptance.
- A question the main thread can answer from what it holds needs no Explorer.
- The Reviewer may read unchanged files to search for existing logic, and no longer writes a coverage statement.
- After a commit, check that none of the Step's work is uncommitted instead of requiring a clean tree; saved review results go to the system temporary directory.
- Shared rules: a final report after a small change no longer loads the writing reference, a test runner's console summary is not machine data, and a complete copy of a reference in context counts as read.

## 2026-11-12 - Concrete instructions and release command

- State each rule as a trigger, an action and a result the agent can check itself, and remove statements that reach the same reader twice.
- Reword the shared writing, machine-data, shell and output-delivery rules the same way.
- Reword the assignment texts the helpers emit to child agents and advisers the same way: one statement per sentence, with the reason where a rule restricts.

## 2026-11-10 - Leaner instructions and Plan validator fixes

- Use `$scoville-workflow-for-codex` as the single explicit invocation. The phrase triggers and the `$scw` alias are gone.
- State scope and reason for the clean-Git gate, staging and duplicate-dispatch rules.
- Link the shared writing, machine-data, shell, output-delivery and Python references directly from SKILL.md, each with its reading condition, instead of chained read-first rules.
- Shorten the shared rules: drop permission disclaimers that have no recorded incident and state scope and reason for the stop rules that remain.
- Reduce output delivery to when the checker is needed, its three calls and how to read a result. Every capture failure now names its next step in the helper's `instruction` field.
- Add contents lists to the operations references.

## 2026-10-30 - Source reading and UTF-8 diagnostics

- Clarify direct source reading and producer-owned instruction-design loading while preserving report evaluation.
- Explain retained bytes, child status and unresolved text interpretation after invalid UTF-8.
- Remove redundant layout wording without changing activation or sibling requirements.

## 2026-10-30 - Capture and diagnostic follow-up

- Support complete command capture without a numeric token limit and retain primary failure diagnostics.

## 2026-10-30 - Shared criteria and focused helper fixes

- Apply common Code quality in implementation and independent review. Focus correction depth while reusing valid evidence.
- Reject whole-item Main assignments before dependent helpers and document the custom selector boundary.
- Retain complete captures and describe the general development cycle.

## 2026-10-29 - Dispatch and correction boundaries

- Resolve linked workspace ancestors without accepting a linked root or redirected records; validate simple inputs early and document existing selector and output options.
- Stop unsupported repeated repairs with findings open; continue supported corrections without a fixed retry counter.
- Use bounded native waits with retained handles and preserve original bytes when command capture fails.

## 2026-10-29 - Follow-up corrections

- Explicitly review defects and regressions across the complete assigned diff; test child read-only scope and clarify copied validator diagnostics.

## 2026-10-29

- Consolidate Step, closure and child-selection rules at their existing owners; keep independent full-diff review, original Step scope and complete evidence.
- Embed writing and shell rules once for fresh children. Load machine-data, interpreter and output-delivery rules when needed; keep retained Explorer rules and Decision identities on follow-up.
- Move running-project upgrade safeguards to Setup's explicitly authorized migration operation.
- Compare generated prompts with identical inputs separately from model behavior. Fresh Explorer and Reviewer text is shorter; Explorer reuse retains its task and binding context.
- Exercise actual fresh/reused Explorer and Step/closure Reviewer assignments with `gpt-6.1-sol / low`, plus two receivers of the actual Reviewer finals. Correct Step selection and open findings are observed; a complete correction-review-commit loop and successful closure remain untested. Strict native transport byte identity is not claimed.

## 2026-10-28 - Review corrections

- Resolve the shared instruction-design reference explicitly in fresh child assignments and reject an incomplete package before dispatch.
- Direct a mismatched retained Explorer to a fresh agent with the current pair; preserve the configured settings.
- Use main-thread terminology in the Step-review assignment.

## 2026-10-28

- Split Step and Work Item control, use the shared instruction-design owner for assignment writing, and give each fresh Reviewer only its selected review policy. Preserve complete evidence and fixed result fields without repeated preflight prose.

- Assess algorithmic costs within reachable input bounds; correct an unsupported complexity claim without demanding an unnecessary algorithm change.

- Let a correction resolve an objection by fixing it, narrowing an unsupported claim or refuting it with evidence; hypothetical hardening does not expand a Step.
- Count an unnecessary mechanism with added state, work or maintenance as a concrete review defect.

- Independently review the complete assigned diff, including affected consumers and existing assertions, and judge whether supplied checks distinguish the claimed result from the relevant failure. Supplied focus does not replace that review.
- Avoid repeating Explorer sources and limits across result fields while preserving distinct findings.

## 2026-10-27

- Distinguish selecting a child from starting it: helper success precedes the unchanged native call; clarify supplemental-context input as file path or stdin.
- Reuse an Explorer only within the same investigation or for follow-ups on its findings; independent requests start fresh without topic IDs or another registry.
- State the observed Sol workflow combination and the Luna/Medium delegation limit in Compatibility without guaranteeing future runs.
- Move implementation and checks into the main thread; remove implementation Executor, route selection, context measurement and threshold replacement.
- Make every Step, correction, evidence-followup and closure Reviewer fresh; retain lean Explorer reuse only.
- Verify the own active main pair, preserve original single-Step scope and Decision bindings, and retain Git review/commit boundaries and nonrepeatable evidence.
- Replace active native probe instructions and README diagrams with Mainloop contracts.

- Require code reviews to inspect simplicity, maintainability, foreseeable extension and clarity for later agents. Trace loops, recursion and scanning calls for avoidable nonlinear repeated work without requiring benchmarks.
- Supply the complete code-review policy to fresh Reviewers and retain it on reuse without adding a review phase.

## 2026-10-20

- Keep required text complete when choosing how to read it. File size and metadata remain optional, and completed reads need no verification reread.

## 2026-10-19

- Write reports as compact lists of checked scope, results and relevant gaps. Group equivalent outcomes and refer to existing evidence instead of retelling the run.
- Apply one shared evidence rule in user and agent exchanges: defend supported conclusions, correct demonstrated errors, and respect user decisions without treating them as factual proof.

## 2026-10-18

- Keep implementation and its checks with the Executor, including tests, project scripts and temporary-script changes. Fix requests keep the current Manager role.
- Retain matching complete results and narrow necessary native state queries by canonical task path, without weakening writer quiescence or context handovers.

## 2026-10-17

- Raise the shared context default to 50% for Explorer, Executor and Reviewer.
- Subagents check their own active context at natural work boundaries and return safely at the shared threshold or after compaction. The manager uses the complete result and actual quiescence for same-task replacement; its duplicate context measurement is removed.

## 2026-10-16

- Group equivalent checks in internal results while preserving checked scope, decisive values, deviations and closure coverage.
- Follow Work Item control, Step review, agent selection and Explorer requests in four focused diagrams with explicit handoffs and correction paths.

## 2026-10-15

- Process complete reports in code, including saved captures and failures. Load the rules before data, preserve required original text, and keep parser errors from echoing stored state. Evaluate producer output before display, retain one-time results, and distinguish saved captures from missing output.

## 2026-10-14

- Compare nested report data in code and display only decisive results and necessary diagnostics, including structured state stored in text fields.


- Project marked Decisions after full source verification; preserve unmarked texts, original Steps and reuse closure context.
- Interpret actual report values through their documented meaning. Allow equivalent wording while preserving exact contracts and unresolved outcomes.
- Process machine reports through code before displaying results. Avoid redundant shared-rule reads and keep check reports focused on decisive evidence.
- Parse machine reports completely and display checked facts and all in-scope deviations. Reuse fully read shared rules across Skills without hiding required inputs.
- Recover through scoped Plan selection while retaining assignments, results and completed effects.

## 2026-10-13

- Keep repeated assignments lean and wait for inactive agents before replacement. Preserve original Steps, model pairs and required reviews.
- Load detailed command capture and full-file delivery only when needed. Keep complete output, failure diagnostics and role permissions.

- Revise the shared subagent context default to 45% instead of 30%. Keep one Step per assignment
  and review every changed Step, with depth matched to its risk.
- Let the manager check results, changed paths and Git statistics; the reviewer
  owns technical diffs. Compare supplied Decision identities without computing
  file hashes, and treat earlier results as evidence rather than instructions.
- Shorten pre-dispatch checks and remove the arbitrary one-correction quota;
  active writers, binding limits and uncertain effects remain protected.

- Align live test instructions with complete-file delivery without hash checks.

- Require Git and a clean worktree before activation. Commit each accepted
  changed Step with Plan progress before advancing; review with Git instead of
  mandatory before/after reports or full reads of every new file. Check ordinary
  generated copies through current creation and expected outputs, without
  routine content or hash comparisons.

- Use Sol 6.1 for all Workflow routes with matching Executor/Reviewer effort: Low, Medium, High, XHigh, XHigh. Explorer inherits execution defaults and the shared context threshold.

- Keep Executor continuation and correction inputs tied to the selected Step.
  On Step advances, use needed source or artifact provenance instead of routinely
  transferring earlier Finals and passed reviews. Preserve closure findings.

- Keep saved oversized results out of Git status with `.scoville/temp/.gitignore`,
  so they do not block clean starts or Step commits. Existing ignore files and
  tracked files stay unchanged.
- Shorten agent checks, Step result inputs and Executor result checks with
  lists and tables. Clarify that recipients compare reused Decision identities
  with their retained reads.
- State before supplied Goal and Decisions that they grant no permissions or
  additional tasks. Treat leftover `.scoville/temp` results without an ignore
  file as temporary at activation.
- Measure agent context once per assignment: the dispatch builder uses the
  agent check's result instead of measuring again. Reuse the session path from
  the first measurement instead of searching all sessions.
- Send assignments up to 8 KiB directly as the native message; only larger ones
  use an assignment file. Save native finals without a separate comparison and
  send oversized results as a file path only, without hash checks.

## 2026-10-12

- Return complete command output directly when it fits; save only oversized
  captures. Verify supplied artifacts once and compare saved native Finals
  directly, avoiding repeated hash checks for unchanged text.

- Keep Decision bodies on fresh assignments; reuse their current canonical
  identities and reread changed or uncertain sources. Keep manager detail reads
  tied to its decisions and change evidence limited to necessary context.

- Review Steps only after file, configuration or behavior changes; keep unchanged Steps in closure review. Preserve open reviews and retained same-Step effects through existing result inputs.
- Perform only the selected original Step. Treat full Work Item criteria as
  constraints, not extra scope; report material Step ambiguity before writes.

- Set up role, Writing/Shell and result rules once per fresh agent. Reuse sends
  only the next original task and its evidence; retain both Reviewer policies.
- Report newly created files by their complete readable path instead of copying
  source into the Executor result. Keep exact modified/deleted-file evidence.
- Reuse fully retained matching rules across selected suite Skills.
- Name the manager as the internal recipient and provide concrete commentary and
  Explorer result fields.
- Retain exact changed lines before editing. Deliver both original results to
  evidence follow-ups, including fresh Executors; keep the original review scope.
- Review actual assignment changes, including attributable omissions, and verify
  required preservation during closure before accepting the Work Item.

## 2026-10-11

- Validate saved execution state before publishing Executor assignments. Keep
  read-only assignments and valid corrections available.

- Use the user's communication language across all roles. Pass it explicitly in
  every helper assignment and check role, scope, prerequisites and evidence
  before actions and results.

- Show saved and validated execution start/resume state before initial execution and corrections in the Manager flow.

- Use short role names with continuing numbers. Resolve native context sessions from the returned agent handle and Manager environment; remove copied session IDs and unused Manager-ID prompt fields.

- Use one ordered agent check, a compact Manager flow and concrete result fields. Preserve complete native finals; block reviews without required change attribution.

- Include minimal attributable change evidence in Executor results so reviewers can inspect the native result without Manager-composed evidence.
- Read required files completely with an agent-chosen method. Remove the document-reading helper and multipart protocol; keep output capture and result delivery separate.
- Give Explorer the same final-only result delivery contract as Executor and Reviewer; prevent duplicate result messages.
- Keep each role's model pair through threshold replacements. Distinguish first
  creation from replacement and return bound replacement arguments from context checks.
- Measure native child context while validating inherited parent metadata;
  keep measurements bound to the child's completed turn.
- Preserve unchanged role inputs on interrupted-child recovery and keep
  replacement pairs separate from explicit user model overrides.

- Execute and review exactly one original Step at a time, then check all Steps and full Acceptance before Work Item closure.
- Reuse Executor and Reviewer within their Work Item and Explorer within the manager thread, using one Setup threshold and bound completed-turn telemetry.
- Use a shared 50% context default. Verify retained context and model pairs before follow-up; keep manager model choices separate from subagent settings.
- Generate unchanged spawn or follow-up assignments through the same helper. Remove active grouped dispatch, always-fresh agents and early-review branches.
- Send selected Step texts unchanged with their binding Work Item fields. Keep other Steps and accumulated history out of Step assignments and reviews. Full context remains available for Work Item closure.

## 2026-10-10

- Delegate planning preparation to the read-only Explorer; the manager writes authorized Plan changes.
- Load command capture and large-result delivery only when needed; preserve complete outputs and role permissions.
- Return Explorer results only through the native final answer, without a duplicate message.

- Add read-only Explorer inquiries with optional Plan context; questions authorize neither implementation nor review acceptance.
- Add independent explore route overrides inheriting unspecified effective execute fields through Setup.

- Keep the existing visible chat as manager for scoped execution, independent review, corrections and Plan closure.
- Remove separate manager startup, control relays, rollover thresholds, transfer handshakes and mandatory run reports from active contracts, helpers and exports.
- Continue the same assignment after host compaction. Preserve exact child handles, complete results, scope, decisions and one-writer ownership.
- Let children choose relevant Skills from the matching build; preserve explicit user invocations. Keep communication to facts needed for correct continuation.
- Ignore legacy manager/context/pin settings on reads; authorized Setup saves remove only those fields.
- Update README, flow diagram and package/runtime consumer tests for the direct manager.

## v0.9.8 - 2026-10-09

- Clarify the reader's program and document paths in generated assignments, including source files read as text.

## v0.9.7 - 2026-10-09

- Start a new run without requiring old agent IDs or shutdown proof. Concrete competing-writer evidence still blocks writing until resolved.

## v0.9.6 - 2026-10-09

- Finish with a brief summary and a link to the full run report, while keeping important open limits visible.

## v0.9.5 - 2026-10-08

- Supply complete source diffs to reviewers without asking them to write source captures. Keep accepted unchanged evidence reusable.
- Permit one effect-free builder input correction after confirmed progress for the same unit, while retaining real caps and uncertain-delivery stops.
- Show valid Startup arguments and retain only relevant handoff facts with explicit file and field identities. Keep routine accepted-result updates with the manager.

## v0.9.4 - 2026-10-07

- Keep manager takeover focused on current work and reuse accepted results. Read earlier reports only for a specific missing or conflicting fact.
- Return a short pass when a review finds no defects and complete routine bookkeeping without another worker or review.
- Provide complete, correctly quoted size-check commands before file-backed manager and worker assignments are read.

## v0.9.3 - 2026-10-03

- Start assignments and report progress with large Plan context by passing an explicit output budget to the bundled selector. Allow one corrected call before starting an agent or sending progress, preserving the complete context.
- Report the currently worked section when several historical Step groups remain in progress. Validate the named section against the saved Plan without resetting other Step statuses.

## v0.9.2 - 2026-10-03

- Resume a paused Plan point before the manager begins its authorized reconciliation or preparation. Keep a merely selected point visibly unstarted and preserve actual Step progress.

## v0.9.1 - 2026-10-02

- Correct a known dispatch-argument mistake once before interrupting the user, provided no agent start or other effect occurred. Missing facts and uncertain starts remain blockers.
- Require the absolute project path and original worker result explicitly when preparing a fresh review.

## v0.9.0 - 2026-10-02

- Choose the manager through Setup or project settings. The default is GPT-6.1 SOL with medium reasoning, retained across manager handoffs.
- Keep questions and progress in the original visible chat, with a clear heading for the active project, Plan and Step.
- Show the run report without its internal issue markers.

## v0.8.3 - 2026-10-02

- Relay necessary user questions and blockers promptly to the visible runner, including their Plan, Step, reason and waiting work. A report-save failure keeps the issue visible.
- Show the actually started Step before dispatch or resumption, including within sequential assignments.
- Preserve steering and decision answers during manager takeover, with explicit current and pending manager ownership.

## v0.8.2 - 2026-10-01

- Remove automatic capacity cleanup and retry. Retain the actual diagnostic and continuation state. Preserve necessary follow-ups and verified handoffs.
- Keep the current Plan point and Step progress clear through pause and continuation, while distinguishing a display mismatch from a changed assignment.

## v0.8.1 - 2026-10-01

- Save active Work Item and Step progress before worker execution, including corrections and recovery.
- Keep sequential assignments current through short write-inactive Step boundaries, resuming the same unfinished worker after Plan updates and due review.
- Record authorized pauses without inventing progress on unstarted work, and select successors with accepted Plan progress.
- Name the visible Workflow chat `SC-WFL PLAN-NNNN` at startup, preserving its title through manager changes and pauses.
- Give new managers, workers and reviewers unique native names automatically. Repeated reviews no longer need permission to repair a name collision.

## v0.8.0 - 2026-09-29

- Build native assignments and manager handoffs with consistent project titles, inherited manager settings and a validated report destination.
- Confirm takeover before reading, consume rollover boundaries once and return completed assignments without another checkpoint.
- Deliver the full result once to the coordinator and keep the child's final confirmation short.
- Let Scoville Setup disable automatic pinning while keeping it enabled by default.

## v0.7.3 - 2026-09-28

- Keep continuation assignments focused on remaining work and its acceptance criteria, constraints and evidence. Completed implementation instructions are no longer inserted automatically.

## v0.7.2 - 2026-09-28

- Send rollover confirmations, archival requests and other coordination messages to the intended chat instead of displaying them locally.

## v0.7.1 - 2026-09-28

- Start Workflow directly in a saved project after installing the suite, without a project setup step or an AGENTS.md block.
- Check coordinator context after worker handoffs and split remaining work after the third handoff of a Step or group.
- Review fixes to previously completed product code before continuing dependent work, while keeping ordinary implementation corrections in their assignment.
- Review only unreviewed changes and reuse earlier assessments for unchanged parts.

## v0.7.0 - 2026-09-27

- Use direct handoffs with receipt messages, without a separate run cursor.
- Handle review findings as new worker assignments. Number workers consecutively and give reviewers the number of the reviewed worker.
- Accept ordinary result messages and explicit reviewer model choices. Completed workers and reviewers archive on the coordinator's message.

## v0.6.5 - 2026-09-27

- Review completed Work Items by default and honor explicit project review boundaries. Checked Step groups can continue until that boundary.
- Reuse available workers for corrections and keep transient infrastructure attempts in local run records.

## v0.6.4 - 2026-09-27

- Set Codex Workflow rollover defaults to 40% for coordinators and 60% for workers, reviewers and fixers.
- Check context before commands expected to add substantial context, keep full logs and exit status, and read large output selectively.
- Group related coordinator state updates while preserving dispatch and rollover recovery.

## v0.6.3 - 2026-09-27

- Archive blocked Workflow workers when they are replaced. Keep a worker open when it will continue after clarification.

## v0.6.2 - 2026-09-26

- Start worker, reviewer and fixer numbering at 1 for each assigned Step range. Keep those counters through rollovers.
- Stop checks after a context handoff and start its successor without waiting for a native turn-end event.
- Preserve existing message authorization in every role assignment and keep helper unit parameters distinct from display titles.

- Keep the live cursor current, reuse loaded contracts, and delegate product-file repairs without repeating dispatch context.
- Load dispatch and rollover contracts before route or context-boundary advice.
- Continue bounded work when telemetry is unavailable and return worker handoffs through the normal role result.

## v0.6.1 - 2026-09-26

- Preserve existing user authorization for internal messages across worker dispatches and coordinator rollovers.
- Identify undelivered results explicitly and respect host-required progress waits without adding polling or archival checks.

## v0.6.0 - 2026-09-25

- Use the calling task as coordinator and dispatch one Step, consecutive Step group or whole Work Item at a time, preserving authored order.
- Keep automatic context rollover at 25 percent for coordinators and above 75 percent for child roles, with project overrides.
- Use separate role counters in S-MNGR, S-WORK, S-REVW and S-FIXR titles.
- Receive complete results directly through native messages and stop child checkpoints after their own work and checks finish.
- Pass the full Work Item once with the assigned range and only relevant constraints. Stop dispatch if the tool truncates the assignment.
- Resume remaining work with compact handoffs and archive predecessors through native takeover messages without polling or archival verification.
- Replace guard generations and transport receipts with a local Markdown run record. Retain results before archiving completed tasks.
- Read project configuration over imported defaults. Setup offers low, medium, high and xhigh. Manually written configuration may use the other Plan reasoning values when the selected model supports them.

## v0.5.0 - 2026-09-24

- Apply configurable writing depth to additional coordinator, worker and reviewer instructions while preserving canonical plan text.
- Bind profile rules and separate supplemental context into dispatch verification.
- Require Scoville Plan v1.8.0 or a selector with the same source_text contract. Report incompatible selectors before dispatch.

## v0.4.7 - 2026-09-24

- Clarify operation routing and required helper use for the coordinator.

## v0.4.6 - 2026-09-23

- Resolve task pairs from the configured routes and raise the second and third repair attempts along the WORK rows.
- Bundle project-contract and coordinator-guard verification with bounded Work Item selection in one read-only preflight call.
- Stop an affected operation when Python or a required helper cannot run instead of reconstructing its result manually.

## v0.4.5 - 2026-09-23

- Route new high-class execution to SOL 6 XHigh with Astra 6 High review, and raise ultra-high execution and review to Astra 6 High and XHigh.

## v0.4.4 - 2026-09-23

- Update route defaults for new workers and reviewers from SOL 6 Low through Astra 6 High.

## v0.4.3 - 2026-09-23

- Route new low-class execution to Luna 6 High and its review to SOL 6 Low.

## v0.4.2 - 2026-09-23

- Use Luna 6, SOL 6, and Astra 6 for new coordinators, workers, and reviewers according to the configured route. Remove Terra from the defaults.
- Verify builder assignments after the native task envelope escapes HTML characters or removes the final newline.

## v0.4.1 - 2026-09-23

- Stop agent-created workers before project access when their native task does
  not contain the complete builder-generated dispatch contract. The gate now
  checks the role, execution unit, Plan lockout, required inputs, delivery
  identity and exact reconstructed prompt bytes.

## v0.4.0 - 2026-09-22

- Ship as `scoville-workflow-for-codex`, a Codex-only Beta inside Scoville Suite.
- Configure context handover thresholds and generate SCW task titles through
  bundled helpers.
- Generate dispatch payloads once and load coordinator rules by phase, with
  retained recovery state for interrupted dispatches.
- Allow exact active-successor evidence to resolve a missing normal-list entry.
  Archive only verified predecessors after guard transfer and turn completion.
- Recover outstanding predecessor chains in order. Verify each archival reply
  and retain its receipt before continuing. Failed or unverified replies stop
  the chain without archiving the current coordinator.

## v0.3.6 - 2026-09-21

- Reserve low-risk routing for fully understood work. Discovery, integration uncertainty and checks needing interpretation use at least medium reasoning.

## v0.3.5 - 2026-09-21

- Keep coordinator-only settings and diagnostic output out of worker and reviewer prompts.

## v0.3.4 - 2026-09-21

- Treat planned routing as a minimum and reassess the full assignment before dispatch. Preserve launched models during repairs and handoffs.
- Require an accepted decision before grouping adjacent Steps.

## v0.3.3 - 2026-09-21

- Keep the active coordinator in the normal task list during rollover. The
  successor proves its unarchived visibility without pinning itself, then alone
  archives its predecessor after that predecessor turn completes.

## v0.3.1 - 2026-09-20

- Separated the initial launcher from active coordinator transitions and fixed
  the parking and ready-task handoff fields.

## v0.3.2 - 2026-09-21

- Check inherited permissions during installation and report actual access failures.
- Keep the coordinator visible while work runs, preserve undelivered answers and require verified successor takeover before retiring a predecessor.

## v0.3.0 - 2026-09-20

- Add explicit first-project setup and separate it from Workflow activation.
- Keep one coordinator and one writer active, with reviewers read-only. This is cooperative coordination, not filesystem enforcement.
- Hand over at accepted work boundaries once measured context reaches 33%, retaining ownership on uncertain starts or delivery.

## v0.2.2 - 2026-09-20

- Keep Workflow continuation event-driven instead of starting recurring turns through persistent Codex goals. Pausing an older goal does not cancel active project work.

## v0.2.1 - 2026-09-20

- Show the active Plan unit when implementation, review, repair or acceptance begins. Keep unchanged waits quiet.

## v0.2.0 - 2026-09-20

- Recover context handoffs after host compaction without duplicate successors or repeated completed work. Conflicting evidence stops continuation.
- Preserve undelivered results and avoid recurring polling while children work.
- Keep Windows prompts UTF-8, preserve Git authorization limits and assign repairs only to unresolved findings.

## v0.1.0 - 2026-09-20

- Add explicit Codex Workflow activation with a coordinator, bounded workers, independent review and model routing.
- Continue the active Plan by default, honoring requested boundaries and unresolved decisions. Use the same checkout unless isolation is explicitly chosen.
- Hand over before context exhaustion, preserve results across compaction and avoid repeated no-progress transfers.
- Keep assignments focused on their Steps and relevant Decisions. Review product changes without requiring a separate reviewer for every routine record edit.
- Keep the coordinator visible through completion so its report reaches the user.
- Keep child reports in English after quoted user requests. The manager translates
  Explorer findings for the user; project content retains its requested language.
