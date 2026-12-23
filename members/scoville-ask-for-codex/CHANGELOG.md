# Changelog

## 2026-12-23 - Claude adviser

The Claude preset now requests Opus 5.6. Your local adviser settings still
apply if you chose a different model.

## 2026-12-15 - Choosing advisers

The README explains which settings apply to a single question, how project
defaults work and what each adviser can read or change.

## 2026-12-01 - README checked against Clear Prose

The configuration example names the `sol` preset before it changes it, and the `claude` limits are called defaults. The suite README describes Ask in its catalog. The README and its development notes were checked against the rules of Scoville Clear Prose, and the sentences that made a reader go back were rewritten.

## 2026-11-30 - Each fact once in the README

The README said twice how each adviser gets the question. It now says it once, where you look for it.

## 2026-11-30 - Shorter description and clearer texts

The description is shorter, because Codex shows a model only about its first 246 characters. The README says which preset is Claude Opus 5.5.

## 2026-11-23 - A shorter README

I rewrote the README. It now says what the Skill does, how to call it, what it needs and where it stops, and leaves out how the suite is built. The Skill itself is unchanged. The requirements name `gpt-6.2-sol` instead of `gpt-6.1-sol`.

## 2026-11-23 - The adviser reads only the review Skill that applies

For a code review the adviser reads the Skill that applies. Before, it was told to read every Skill folder that was named, and that instruction named Scoville UI for every code review.

The entry of 2026-11-21 was headed "Large questions reach the adviser in a Windows sandbox". Shown was only that the file is created there. The adviser in that sandbox still cannot read it. I corrected the heading.

The size checker names the process ID when a capture was interrupted and its cleanup is unconfirmed, as it already did after a timeout. The delivery reference now says what that ID is for: resolve the state of that process before a rerun.

## 2026-11-21 - The file for a large question is created in a Windows sandbox

A question too large for the adviser's message is handed over as a file by the size checker. In Codex's Windows sandbox that failed, because hard links are refused in the temporary folder the helper creates, and the session shortened the question instead. The checker now gives the file its final name by rename on Windows, where rename refuses an existing name as the hard link does elsewhere. Checked inside that sandbox with the checker itself. I have not repeated an Ask review with a large question.

## 2026-11-21 - Presets use the 6.2 models

The shipped `sol` preset names `gpt-6.2-sol` instead of `gpt-6.1-sol`. The `astra` preset names `gpt-6.2-astra`, the ID my Codex session reported, instead of `gpt-6-astra`. Adviser choices saved in a project keep their values. The helper tests pass with the new defaults. I have not run them in Codex yet.

## 2026-11-20 - Python is required

The runtime helper rule now has the same wording as in every Skill of the suite: helpers need Python 3.11+, and without it, or after a helper error, the affected operation stops and reports the cause. Behavior does not change here. The general edition dropped its manual no-Python routes, so one wording now serves both editions.

## 2026-11-20 - Reviews use the installed Skills

For a code review the adviser is told to review with Scoville Code, and with Scoville UI for interface changes, where these are installed beside Ask. Where they are not, it reviews without a Skill. Ask no longer sends the code rules along as text and no longer packages a copy of them. Not tried under Codex yet.

## 2026-11-19 - One wording per rule

The rule for reference and scope of a clarification or follow-up stands once, in the entry point. The shared code rules no longer end with questions that repeated them; a reviewer checks every rule in order.

## 2026-11-19 - Review questions

The shared code criteria count work across calls. A reviewer checks each question in order and reports the defects it shows.

## 2026-11-19 - Compatibility before release

- Shared code rules: a break in compatibility is usually wanted while a product has not been released; "during development" also described released software.

## 2026-11-18 - One finding format for advisers

- Each rule is stated once. The final check asks whether the work does what the Skill requires instead of listing the rules again. Not tested with models yet.

## 2026-11-16 - Reviewers answer two questions first

- Shared review rules: a reviewer answers the questions on reloaded values and on state across a change first, by file and line. A missing line is a finding; a comment or an argument is not such a line.

## 2026-11-16 - Holder of assigned state

- Shared code rules: the rule on assigned state names its holder, an element, list or record whose content the new path changes, also when the item the state points to stays untouched.

## 2026-11-16 - Assigned state is set again; a named bound for few items

- Shared code rules: where the old path assigned a selection, a value, the focus or a flag, the new path sets the same value after each of its steps. The author no longer has to judge whether that state can change.
- Shared code rules: a query, request, read or parse per item stays only where code, the contract or a project rule that the author names bounds the real callers to a few items.

## 2026-11-16 - Reloads inside helpers

- Shared code rules: the question about a value that is loaded again also covers loads inside the helpers the path calls.

## 2026-11-15 - Rules that contradicted each other

- Question and request files are new files in the system temporary directory, outside the project.
- A necessary clarification from the adviser is answered with the retained request and keeps its reference and scope; a requested follow-up gets a new reference and an explicit scope.
- A preset in a later settings layer also overrides the inline fields of an adviser from an earlier layer, unless the later layer supplies its own `advisers` list.
- A code review uses the Code quality rules supplied with the assignment, including the rule on protection in proportion.
- Shared rules: a reply uses the language of the request, while a record or file you edit keeps the language it is written in. Files saved with `--publish-full` are delivered output, so cleanup leaves them in place. A rule that holds only until something happens states that end in the rule.

## 2026-11-14 - Resolve code-review choices from the project

- Shared code-quality rules distinguish choices the request and project already settle from material choices that need the user. Advisers still review read-only and report findings without choosing or implementing.

## 2026-11-14 - Goodhart corrections

- The adviser applies the Code quality rules to a code review only.
- The Claude adviser names a missing checked result as an evidence gap instead of asking back.
- Remove test-harness wording from the request rules and replace a configuration example that matched a test task.
- Shared rules: a final report after a small change no longer loads the writing reference, a test runner's console summary is not machine data, and a complete copy of a reference in context counts as read.

## 2026-11-12 - Concrete instructions and release command

- State each rule as a trigger, an action and a result the agent can check itself, and remove statements that reach the same reader twice.
- Reword the shared writing, machine-data, shell and output-delivery rules the same way.
- Reword the assignment texts the helpers emit to child agents and advisers the same way: one statement per sentence, with the reason where a rule restricts.

## 2026-11-11 - Size check for placed components and tested models

- Name the minimum model and reasoning effort in the README.

## 2026-11-10 - Leaner instructions and Plan validator fixes

- Switch the `fable` preset to `claude-fable-5-2`, which needs Claude Code 2.1.321 or newer.
- Rewrite the retry and respawn rules so that scope, reason and the required go-ahead stand in one sentence.
- Link the shared writing, machine-data, shell, output-delivery and Python references directly from SKILL.md, each with its reading condition, instead of chained read-first rules.
- Shorten the shared rules: drop permission disclaimers that have no recorded incident and state scope and reason for the stop rules that remain.
- Reduce output delivery to when the checker is needed, its three calls and how to read a result. Every capture failure now names its next step in the helper's `instruction` field.

## 2026-10-30 - Source reading and UTF-8 diagnostics

- Clarify direct source reading and producer-owned instruction-design loading while preserving report evaluation.
- Explain retained bytes, child status and unresolved text interpretation after invalid UTF-8.
- Remove redundant layout wording without changing activation or sibling requirements.

## 2026-10-30 - Capture and diagnostic follow-up

- Keep received Claude answers usable when raw-response storage fails and report the storage error without another consultation.
- Use private user-owned temporary storage for responses and large assignments.
- Support complete command capture without a numeric token limit and retain primary failure diagnostics.

## 2026-10-30 - Shared criteria and focused helper fixes

- Deliver large native assignments through the existing complete-file route and apply common code-review criteria.
- Retain original CLI responses and exits before interpretation, preserve literal requests and exact budget values, and leave unproven runtime metadata unknown.
- Document read-only manual configuration validation and the general development cycle.

## 2026-10-29 - Focused native delivery

- Give native advisers exact Writing and review-rule paths instead of embedding those complete texts; retain role rights, delivery contracts and original questions.
- Keep caller literal protection before framing and answer protection in the Adviser source shared with Claude.
- Use gpt-6.1-sol/high for the shipped sol preset while preserving project overrides.
- Preserve bounded native handles and original capture failure bytes. Targeted Sol/low receivers and recorded Claude CLI transport were checked; Claude model behavior remains untested.

## 2026-10-29 - Follow-up corrections

- Load data rules before requesting output, provide the Claude adviser output-rule path and document the user configuration route for special reasoning levels.

## 2026-10-29 - Focused adviser instructions

- Shorten shared adviser framing and consolidate native collection rules while preserving independent questions, exact handles, complete answers and explicit failures.
- Load machine-data rules before reports or structured state, and load command, interpreter and delivery detail only when needed. Keep packaged references directly usable.
- Preserve the complete rule context in Claude follow-ups and keep request/resume interfaces unchanged.
- Check native review and consultation cases with `gpt-6.1-sol / low`, plus local helper consumers and a Claude CLI double. No current Claude provider behavior test or exact transmitted-byte comparison is claimed.

## 2026-10-28 - Adviser prompt clarity

- Route composed adviser questions and follow-ups to the shared instruction-design rules while preserving literal questions and transport contracts.
- Resolve the shared instruction-design reference to its packaged absolute path in native and Claude assignments; reject an incomplete package before dispatch.
- Dispatch independent adviser routes within host limits without a native-first requirement; show collection branches in one flow.
- State the no-tests adviser boundary and native delivery exception consistently, and remove repeated completion guidance.
- Clarify Claude's read-tool-only prompt, including caller-supplied machine-data checks when code execution is required.

## 2026-10-28

- Assess algorithmic costs within reachable input bounds; correct an unsupported complexity claim without demanding an unnecessary algorithm change.

- Count an unnecessary mechanism with added state, work or maintenance as a concrete review defect.

## 2026-10-27

- Require code reviews to inspect simplicity, maintainability, foreseeable extension and clarity for later agents. Trace loops, recursion and scanning calls for avoidable nonlinear repeated work without requiring benchmarks.
- Include the complete code-review policy in native and Claude review prompts. Consultation prompts stay unchanged.

## 2026-10-20

- Keep required text complete when choosing how to read it. File size and metadata remain optional, and completed reads need no verification reread.

## 2026-10-19

- Write reports as compact lists of checked scope, results and relevant gaps. Group equivalent outcomes and refer to existing evidence instead of retelling the run.
- Apply one shared evidence rule in user and agent exchanges: defend supported conclusions, correct demonstrated errors, and respect user decisions without treating them as factual proof.
- Defend supported adviser conclusions with decisive facts across native and Claude consultations. Revisions name the demonstrated correction; confidence or pressure to agree does not establish a fact.
- Exchange disputed claims neutrally and preserve unresolved disagreements and valid alternatives.

## 2026-10-18

- Retain canonical adviser paths and complete answers. Narrow uncertain native-state queries and match actual messages to the current question; a wait summary is no answer.
- Scope direct tool requests before display when code preprocessing is unavailable.

## 2026-10-15

- Process complete reports in code, including saved captures and failures. Load the rules before data, preserve required original text, and keep parser errors from echoing stored state. Evaluate producer output before display, retain one-time results, and distinguish saved captures from missing output.

## 2026-10-14

- Compare nested report data in code and display only decisive results and necessary diagnostics, including structured state stored in text fields.


- Interpret actual report values through their documented meaning. Allow equivalent wording while preserving exact contracts and unresolved outcomes.
- Process machine reports through code before displaying results. Avoid redundant shared-rule reads and keep check reports focused on decisive evidence.
- Parse machine reports completely and display checked facts and all in-scope deviations. Reuse fully read shared rules across Skills without hiding required inputs.
- Accept zero for no helper spend cap, preserve positive caps and request settings, and keep provider limits and timeouts.

## 2026-10-13

- Give advisers the conditional delivery path and stop prompt creation when that required source is missing.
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

- Order native answer preparation, delivery and collection before dependent use.

- Read required files completely with an agent-chosen method. Remove the document-reading helper and multipart protocol; keep output capture and result delivery separate.

## 2026-10-10

- Load command capture and large-result delivery only when needed; preserve complete outputs and role permissions.
- Keep agent messages and internal commentary compact. Reference readable source text instead of copying it; preserve required facts and exact controls.
- Keep the full reading procedure in one reference and load host command details when needed. Preserve complete reads and existing permissions.

## v1.4.14 - 2026-10-10

- Reject direct Python script capture before execution with an actionable no-start diagnostic; preserve explicit interpreter calls and source reads.

## v1.4.13 - 2026-10-10

- Save temporary read captures only when the current role and phase permit that specific file. Keep takeover and complete-reading safeguards.

## v1.4.12 - 2026-10-09

- Use exact search paths and keep filename patterns in rg's -g filters. Existing files, directories and regular expressions remain available.

## v1.4.11 - 2026-10-09

- Keep the verified Python interpreter and all required arguments when capturing a helper command. Small direct calls remain available.

## v1.4.10 - 2026-10-09

- Clarify the reader's program and document paths in adviser instructions, including source files read as text.

## v1.4.9 - 2026-10-09

- Preserve command sessions, all output chunks and final exit status through adviser work. Keep the verified reader path unchanged between document parts or Skills.

## v1.4.8 - 2026-10-09

- Use a complete reader command when continuing document reads, and an existing directory with a file filter when searching. Prefer direct shell commands for simple file inventories.

## v1.4.7 - 2026-10-09

- Keep adviser inputs on the bounded reader route and deliver the adviser result separately. Preserve literal reader arguments, output limits and failure status.

## v1.4.6 - 2026-10-08

- Make independent adviser dispatch and return handling easier to follow, with complete input and role boundaries preserved.

## v1.4.5 - 2026-10-08

- Clarify the shared writing and document-reading instructions so the next action and its prerequisites are easier to identify.

## v1.4.4 - 2026-10-08

- Diagnose shortened output from the observed failing layer; a later shortened query does not prove that the original capture lost information.

## v1.4.3 - 2026-10-08

- Bind native adviser instructions to the reader and its document input, with complete output and command-session handling.
- Use valid native task names and keep adviser roles and transfer boundaries explicit.

## v1.4.2 - 2026-10-08

- Give native advisers complete bounded UTF-8 read commands for assignments and references. Keep source reads read-only and preserve necessary oversized-result delivery. The Claude delivery route is unchanged.

## v1.4.1 - 2026-10-07

- Allow native advisers to check input size before large reads. Preserve Python launcher arguments in the shared size-check command and keep the Claude delivery route unchanged.

## v1.4.0 - 2026-10-07

- Deliver complete native adviser answers through compaction or a hashed temporary file when they exceed the known output limit. Keep the Claude answer-delivery route unchanged.
- Execute prepared Claude requests against their selected project instead of reading configuration from an unrelated shell directory.
- Report unreadable request files and invalid directories with the affected argument and exact path, without partial success output.

## v1.3.0 - 2026-10-02

- Prepare Claude questions and follow-ups directly from text files, retaining saved settings and explicit overrides.
- Catch invalid workspaces and adviser settings before starting a consultation, with the bad value and its source in the diagnostic.
- Check native adviser availability through the host. The unused model-catalog helper has been removed.

## v1.2.1 - 2026-10-01

- Accept a complete native adviser final without a separate startup acknowledgement. Keep incomplete results open and route necessary follow-ups to the same exact handle.
- Remove automatic capacity cleanup and retry. Keep completed answers, pending advisers and the actual failure diagnostic.
- Keep Claude consultations available for an explicitly requested follow-up without an automatic closing question.

## v1.2.0 - 2026-10-01

- Use native Codex agents for independent advisers and collect their complete final answers in the caller. Separate sidebar chats are no longer required.
- Retain the same adviser handle for necessary follow-ups. End completed turns without queued routine acknowledgements.
- After a definite capacity refusal with no agent created, allow one bounded cleanup of eligible completed advisers and one unchanged retry. Preserve answers, pending questions and actual failure diagnostics.
- Build directly usable native dispatch arguments and prompts with the packaged helpers. Claude CLI keeps its existing session route.

## v1.1.1 - 2026-09-29

- Keep the calling chat waiting after native wait timeouts so completed reviews are collected without another user message.
- Preserve consultation references separately from reviewed scopes in clarifications and result matching.

## v1.1.0 - 2026-09-29

- Build adviser requests with consistent SC-ASK-MODEL titles and collect native answers in the calling chat.
- Keep follow-up questions in the same native chat or Claude session. The caller asks whether the consultation should remain open and handles closure.
- Configure automatic adviser pinning through Scoville Setup, enabled by default.
- Remove obsolete separate authorization fields from Claude requests.

## v1.0.5 - 2026-09-28

- Name adviser chats SC · ASK · MODEL · Caller title, keeping technical model IDs and follow-up identities unchanged.

## v1.0.3 - 2026-09-27

- Explain invalid adviser settings and project configuration with concrete correction guidance.

## v1.0.2 - 2026-09-26

- Carry complete adviser instructions and existing reply authorization in mixed consultations, with task IDs separate from host identifiers.
- Preserve explicitly selected adviser presets when defaults name another adviser.
- Require matching sender, reference and reviewed scope before accepting an answer.
- Keep Claude timeout state separate from native return destinations and require explicit authority to resume.

## v1.0.1 - 2026-09-26

- Make separate adviser chats explicit in the Skill invocation so host task rules do not redirect Ask into subagents.
- Carry existing user authorization into native adviser assignments instead of treating the dispatch as permission to reply.
- Report undelivered answers with their destination and retain the complete answer for recovery. Respect host-required progress waits.

## v1.0.0 - 2026-09-25

- Combine adviser selection, native tasks and Claude CLI in Scoville Ask for Codex.
- Use S-ASK titles with the uppercase model ID and exact caller title without changing sidebar placement.
- Create native adviser chats directly and collect their answers through native messages. Keep the Claude CLI route unchanged.
