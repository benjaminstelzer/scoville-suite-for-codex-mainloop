# Scoville Plan

A week into a project, remembering what you decided is usually easier
than remembering why. Scoville Plan keeps both in the repository, along
with what you've finished and what still needs work.

Use it when one change depends on another or when the work will take
several sessions. Agree on the requirements and how you'll check them
before writing code. Get a second opinion where it helps and revise the
Plan when the facts change. A small fix can stay small.

Scoville measures chili heat. If the Plan takes longer to read than the
change takes to make, I've probably overdone it.

[Plan Viewer](https://github.com/benjaminstelzer/scoville-plan-viewer/releases/latest)
shows these records on Windows, macOS and Linux.

## How it works

The agent keeps the records in your repository as Markdown files.

- Open `PROJECT_INDEX.md` to find the active Plan.
- `docs/plans` contains the Plans and their Work Items. Each Work Item
  lists its status, dependencies, acceptance criteria and Steps in order.
  You can see the status of each Step.
- `docs/decisions` records the choices you've confirmed. An open question
  stays a proposal. Only the work that depends on the answer has to wait.

Before starting the next item, the agent checks the current files against
the Plan. It records progress as it goes and checks the acceptance criteria
before marking the work as finished.

The bundled validator checks the structure and links. It can tell you
whether the record is complete. It can't tell you whether the result
recorded there is true.

## What it costs

Maintaining the records takes tokens and time.

## How to use

```text
Use Scoville Plan to create an implementation plan for migrating the billing schema, including dependencies and acceptance criteria.
```

```text
Plan the billing migration in the repository so another session can carry out each step without this conversation.
```

State the result you want and the constraints that matter. Plan asks only when
an unknown would materially change the solution. It writes the records and
doesn't start agents to do the work. New Plans use the language of your task.

To correct a record, ask “Review and correct PLAN-0001.” A review alone
leaves the files untouched.

Ask for cleanup if you want to shorten old Plans and Decisions. To remove
expired or superseded Decisions, ask for that explicitly. Before deleting
a file, the agent checks that its contents are committed or that you've
approved the deletion.

The [authoring guide](scoville-plan/references/authoring.md) has the templates
if you write Plans by hand.

## Install

Needs read and write access to the repository
and Python 3.11+ for its bundled helpers.

Use `gpt-6.2-sol` at medium reasoning effort or higher. Below that, steps get
skipped more often.

It comes with the suite. Install every Skill from
[the suite's packages](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/packages) - partial
installations aren't supported.

## Limitations

Edit Plan records in one session at a time. There is no file lock.
Two sessions editing the same record can overwrite each other's changes
without warning.

## Background

On long projects I found myself keeping every old note, just in case.
Eventually, finding the current decision took longer than it should.
That's why Plan can shorten older records while keeping the decisions
and results you still need.

I tried ten everyday planning tasks once per model. With Plan,
`gpt-6.2-sol` completed all ten and Claude Opus 5.5 completed nine.

Read the [instructions the agent follows](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/packages/scoville-plan/scoville-plan/SKILL.md).
Sources: the [Agent Skills specification](https://agentskills.io/specification),
[OpenAI's coding-agent best practices](https://developers.openai.com/codex/learn/best-practices)
and [Michael Nygard's architecture decision records](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions).

## Developer links

[Source](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-plan) | [Tests](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-plan/development/tests) | [Notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-plan/development/README.md)

## License

MIT. See [LICENSE](LICENSE).
