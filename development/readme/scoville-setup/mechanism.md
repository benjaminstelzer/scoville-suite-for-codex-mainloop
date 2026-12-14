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
