## How it works

Ask for a handoff when you want one. A request for a summary, a full
context window or the end of a session won't trigger it.

The agent uses the conversation and the sources already named in it.
It doesn't do new research, edit files, run builds or start tests.
You get the state of the work at the point when you asked.

- The prompt preserves decisions, permissions and blockers.
- It marks missing information as `unknown` and replaces secrets with
  `[redacted]`.
- It ends with one to three next steps. The next agent has to check the
  current state before acting. The handoff grants no additional permissions.
