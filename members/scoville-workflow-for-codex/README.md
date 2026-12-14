# Scoville Workflow for Codex

Give Workflow a Plan and tell it where to stop. The agent in your Codex
chat implements one Step at a time, checks the result and asks a fresh
reviewer to look at the change before it moves on.

Scoville measures chili heat. Workflow keeps one cook at the stove and has
someone else taste before anything is served. Earlier versions had more cooks.
The chili did not improve.

You can run a whole Plan or just one Work Item. For a small fix, arranging
the reviews may take longer than fixing the problem.

## How it works

```mermaid
flowchart TD
  start["You call $scoville-workflow-for-codex"] --> ready{"Does your chat run the configured model? For a new run: is the Git workspace clean?"}
  ready -->|No| stop["Workflow doesn't start coding and says what is missing"]
  ready -->|Yes| step["Main chat implements the next Step and runs its checks"]
  step --> review["A fresh Reviewer checks any changes"]
  review -->|Defect| step
  review -->|Pass| commit["Commit the Step and the Plan"]
  commit --> more{"More Steps?"}
  more -->|Yes| step
  more -->|No| closure["For multiple Steps, a fresh Reviewer checks the whole Work Item"]
  closure -->|Defect| step
  closure -->|Pass| done["Close the Work Item and continue"]
```

- The main agent follows the Steps as written. It plans, writes code,
  runs checks and commits the work in your current chat.
- Each Reviewer starts fresh and has read-only instructions. For a Work
  Item with one Step, the same review covers the acceptance criteria.
  For several Steps, another Reviewer checks the result as a whole.
- Questions, ideas and change requests that need investigation go to a
  read-only Explorer. The main chat answers you and updates the Plan. Neither
  Explorer nor Reviewer writes code or Plan records, and neither runs tests.
- Calling Workflow allows it to commit accepted Steps and their Plan records,
  unless you or the project rules say otherwise. A new run needs a clean Git
  workspace. Workflow won't clean up or commit earlier work to get one.
- When Codex compacts the chat, Workflow carries on in the same chat from the
  Plan, Git and the actual results.

## What it costs

Reviews and the corrections they find add tokens and time. Every review starts
a fresh agent. An Explorer can keep its context for follow-up questions.

## How to use

In a saved Codex project:

```text
Use $scoville-workflow-for-codex to execute the active Scoville Plan in this saved project.
```

Name `$scoville-workflow-for-codex` to start or resume a run. Saying
“execute the Plan” alone won't start it. To limit the run, specify a Work
Item or a stopping point. You can ask questions or stop at any time.
The agent records progress and open questions in the Plan. Stopping a
run leaves unfinished work open. Workflow answers in the language of your
latest message unless you ask for another one.

## Install

Workflow needs Codex desktop with native agents, Python 3.11+ and Git. It only
comes with [Scoville Suite for Codex Mainloop](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop),
and every Scoville Skill has to come from
[that suite's packages](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/packages).
The suite README has the install request and the steps for moving from an
earlier Codex suite.

## Configuration

| Setting | Default model | Reasoning |
| --- | --- | --- |
| `workflow.main` | gpt-6.2-sol | high |
| `workflow.review` | gpt-6.2-sol | xhigh |
| `workflow.explore` | gpt-6.2-sol | high |

Change them with Scoville Setup between runs. It saves them in
`.scoville/config.json`. Before coding, Workflow checks that your chat
actually runs the main model and reasoning level. Setup can't switch that for
you - you change the chat's model in Codex.

## Limitations

Codex keeps the agent threads of earlier assignments, so longer Workflow runs
and Scoville Ask consultations can hit its agent limit. I recommend raising it to 256
in `~/.codex/config.toml`. Add the section if it's missing:

```toml
[agents]
max_concurrent_threads_per_session = 256
```

The [Codex configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference)
describes the setting. If an agent still fails to start, the affected operation
stops, reports the failure and keeps its progress for the next run.

## Background

The [operations reference](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/packages/scoville-workflow-for-codex/scoville-workflow-for-codex/references/operations.md) has the full procedure. Sources: the
[Agent Skills specification](https://agentskills.io/specification) and
[OpenAI's coding-agent best practices](https://developers.openai.com/codex/learn/best-practices).

## Developer links

[Source](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-workflow-for-codex) | [Tests](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-workflow-for-codex/development/tests) | [Notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-workflow-for-codex/development/README.md)

## License

MIT. See [LICENSE](LICENSE).
