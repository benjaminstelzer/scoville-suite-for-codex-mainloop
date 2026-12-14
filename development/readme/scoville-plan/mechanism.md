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
