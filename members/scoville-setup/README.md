# Scoville Setup

Which model will review the next change? Will Ask consult the advisers
you picked for this project or use the defaults?

Scoville Setup shows the settings that apply to your project, including
defaults for anything you haven't set. It saves changes only when you ask.

The Scoville scale tells me how hot a chili is before I take a bite. I'd
like to know which model I'm using before a three-hour run, too.

## How it works

Setup shows you which settings apply without creating or changing a file.
Between runs, it can save the changes you request in `.scoville/config.json`.

- **Workflow** has separate settings for the main chat, Reviewers and
  Explorers. For each, choose a model and a reasoning level (`low`,
  `medium`, `high` or `xhigh`).
- **Ask** lets you choose advisers and set limits for Claude calls.
- **Before saving**, Setup checks your changes and leaves unrelated settings
  alone.

Setup can't switch the model in an open chat. It doesn't start Workflow,
other agents or tests.

## How to use

```text
Use Scoville Setup to show this project's settings.
```

```text
Use Scoville Setup to set the Workflow review reasoning to high.
```

If you're upgrading from an earlier Codex suite, ask Setup to clean up
the old Workflow settings once. Specify the main model and reasoning
level. Setup asks about anything unclear and keeps your Ask settings
and other unrelated choices.

## Install

Setup needs Python 3.11+. It comes with [Scoville Suite for Codex Mainloop](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop) and isn't available on its own. Install every Skill from
[the suite's packages](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/packages) -
partial installations aren't supported.

## Background

Saving a setting is easy. Getting the next run to use the same value
you just saw on screen is the part that matters. Setup uses the same
configuration checks as Ask and Workflow.

Read the [instructions the agent follows](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/packages/scoville-setup/scoville-setup/SKILL.md).

## Developer links

[Source](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-setup) | [Tests](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-setup/development/tests) | [Notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-setup/development/README.md)

## License

MIT. See [LICENSE](LICENSE).
