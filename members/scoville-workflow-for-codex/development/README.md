# Development

The visible chat plans, implements and checks one original Step at a time,
with read-only Explorer and fresh Reviewer agents. Package tests cover the code
that consumes model and config settings. They also cover read-only Explorer
inquiries, independent settings inheritance, the complete delivery of UTF-8 assignments,
source scope, exclusions and failure paths. They do not establish how the
native roles behave, how compaction works or whether a stop is obeyed.

For those claims, use the [native probes](live-agent-probes.md). Run them only when authorized and isolated. Historical test-result reports describe earlier
architectures whose contracts have since been removed. Do not apply these
reports to a current run. No measured performance claim
follows from shorter sources or passing unit tests.

The [source](../scoville-workflow-for-codex/) and tests live in the suite.
Install the verified built package. From this member directory run:

```text
python -B -m unittest discover -s development/tests
```
