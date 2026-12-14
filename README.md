# Scoville Suite for Codex Mainloop

Give Codex a Plan and tell it how far to go. The agent in your current
chat writes the code, checks the result and records progress one Step at
a time. A fresh reviewer checks each change. You can ask a question or
stop the work in the same chat.

This edition needs Codex desktop. For Claude Code and other Agent Skills
hosts, use [Scoville Suite](https://github.com/benjaminstelzer/scoville-suite).
That edition leaves out Workflow, Ask and Setup.

Scoville measures chili heat. Adding more instructions to an agent is
easy. Figuring out which ones actually help takes a little longer.

| Skill | What it does |
| --- | --- |
| [Workflow](members/scoville-workflow-for-codex/README.md) | Works through a Plan in the current chat and assigns independent reviews. |
| [Code](members/scoville-code/README.md) | Finds the cause of a bug, implements changes and checks the result. |
| [Plan](members/scoville-plan/README.md) | Records what you've decided, what you've finished and what's still open. |
| [UI](members/scoville-ui/README.md) | Builds and audits interfaces with the project's framework and design system. |
| [Handoff](members/scoville-handoff/README.md) | Gives you a prompt to continue unfinished work in another chat. |
| [Ask](members/scoville-ask-for-codex/README.md) | Gets independent advice from the advisers you choose. |
| [Setup](members/scoville-setup/README.md) | Shows and saves the project's Scoville settings. |
| [Project Context Cleanup](members/scoville-project-context-cleanup/README.md) | Adds and revises project rules without losing what made them useful. |
| [Skillwriter](members/scoville-skillwriter/README.md) | Helps you write and review Skills and reusable prompts. |
| [Clear Prose](members/scoville-clear-prose/README.md) | Writes German and English text that you follow on the first reading. |

## Install

Use Codex desktop with native agents. If you want Ask to consult Claude,
install the Claude Code CLI and sign in. The bundled helpers need
Python 3.11 or later. If Python is missing, the agent stops at the step
that needs it and tells you why.

Use `gpt-6.2-sol` at medium reasoning effort or higher. Below that, steps get
skipped more often.

Give your agent this request.

```text
Install and enable the complete suite for all my projects from the packages/ directory of https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop.
Preserve personal settings and unrelated Skills. Ask before overwriting conflicting customizations.
Report the installed location and whether the host discovers every member.
```

If your host can't install from GitHub, download the repository and copy each
`packages/<name>/<name>/` directory into the host's Skills location. Don't mix
standalone and suite copies of the same Skill.

Longer Workflow runs can hit Codex's
agent limit - see [Workflow](members/scoville-workflow-for-codex/README.md#limitations).

### Upgrading

Update all the Skills in your edition together. Keep your project settings
and leave unrelated Skills in place.

If you're moving from an earlier Codex suite, finish and commit your
current Work Item first. Then install Mainloop, reload Codex and ask Setup
to show your project settings.

If Setup finds old Workflow settings, ask it to clean them up and specify
the main model and reasoning level. If Git tracks the settings file,
commit the updated file.

## Configuration

Scoville Setup shows and saves model choices and Workflow settings in
`.scoville/config.json`. Missing values use the bundled defaults. The
[Workflow](members/scoville-workflow-for-codex/README.md#configuration) and
[Ask](members/scoville-ask-for-codex/README.md#configuration) READMEs explain
them.

## Background

I started building these Skills because an agent could follow every rule
I gave it and still miss the point of the task. I try changes in my own
projects and turn recurring problems into test cases. The
[development notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/docs/README.md)
explain which ideas helped and which ones mostly added work.

## Developer links

Sources, tests and notes for every Skill live in this repository. The
[build guide](development/shared/build/fragments.md) covers builds and checks.

- **scoville-code**: [Source](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-code) | [Tests](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-code/development/tests) | [Notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-code/development/README.md)
- **scoville-plan**: [Source](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-plan) | [Tests](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-plan/development/tests) | [Notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-plan/development/README.md)
- **scoville-ui**: [Source](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-ui) | [Tests](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/development/tests/test_build_suite.py) | [Notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-ui/development/README.md)
- **scoville-handoff**: [Source](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-handoff) | [Tests](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-handoff/development/tests) | [Notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-handoff/development/README.md)
- **scoville-workflow-for-codex**: [Source](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-workflow-for-codex) | [Tests](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-workflow-for-codex/development/tests) | [Notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-workflow-for-codex/development/README.md)
- **scoville-ask-for-codex**: [Source](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-ask-for-codex) | [Tests](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-ask-for-codex/development/tests) | [Notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-ask-for-codex/development/README.md)
- **scoville-setup**: [Source](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-setup) | [Tests](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-setup/development/tests) | [Notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-setup/development/README.md)
- **scoville-project-context-cleanup**: [Source](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-project-context-cleanup) | [Tests](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/development/tests/test_build_suite.py) | [Notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-project-context-cleanup/development/README.md)
- **scoville-skillwriter**: [Source](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-skillwriter) | [Tests](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/development/tests/test_build_suite.py) | [Notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-skillwriter/development/README.md)
- **scoville-clear-prose**: [Source](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-clear-prose) | [Tests](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/development/tests/test_build_suite.py) | [Notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-clear-prose/development/README.md)

## License

The bundled Skills use the MIT license. Each package includes its `LICENSE` file.

