## How it works

- Plan keeps a Plan, its Work Items and your Decisions as Markdown files in the
repository. Plans and their Work Items are in `docs/plans`, Decisions in
`docs/decisions`, and `PROJECT_INDEX.md` names the active Plan. A Work Item has
a status, dependencies, acceptance criteria and ordered Steps, each with a
status.
- Before the next item starts, the agent checks the current sources and not
  only the record.
- Progress is recorded as it is observed. Finished means the acceptance
  criteria were checked.
- Confirmed choices become Decisions. Open questions stay proposals and block
  only the work that depends on them.
- A bundled validator checks structure and references. It can't tell whether
  an acceptance result is true.
