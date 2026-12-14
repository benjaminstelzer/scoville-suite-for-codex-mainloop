# Development

The main agent plans, implements and checks each Step in the current chat.
Explorers investigate questions and fresh Reviewers check the results.

Package tests cover the model settings each agent receives, read-only
requests to Explorers, delivery of complete UTF-8 assignments, which files
agents may read and what happens when an operation fails.

To check how agents actually respond to a stop request or what happens
after Codex summarizes a long chat, use the [native probes](live-agent-probes.md).
Run them only with permission and in isolation. Older reports describe
designs that have since been replaced. Neither shorter instructions nor
passing unit tests establish that the current version performs better.

The [source](../scoville-workflow-for-codex/) and tests live in the suite.
Install the verified built package. From this member directory run:

```text
python -B -m unittest discover -s development/tests
```
