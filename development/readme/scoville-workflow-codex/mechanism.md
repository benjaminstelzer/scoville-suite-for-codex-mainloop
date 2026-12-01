## How it works

```mermaid
flowchart TD
  start["You call $scoville-workflow-for-codex"] --> ready{"Does your chat run the configured model? For a new run: is the Git workspace clean?"}
  ready -->|No| stop["Workflow doesn't start coding and says what is missing"]
  ready -->|Yes| step["Main chat implements the next Step and runs its checks"]
  step --> review["If the Step changed something: fresh Reviewer reads the change"]
  review -->|Defect| step
  review -->|Pass| commit["Commit the Step and the Plan"]
  commit --> more{"More Steps?"}
  more -->|Yes| step
  more -->|No| closure["If the Work Item has more than one Step: fresh Reviewer checks it against its Acceptance"]
  closure -->|Defect| step
  closure -->|Pass| done["Close the Work Item and continue"]
```

- The chat you're in does the work. It plans, codes, runs the checks and
  commits, one Step at a time, exactly as the Plan states it.
- Each Reviewer is fresh and read-only. If the Work Item has a single Step,
  the review of that Step covers the Acceptance.
- Questions, ideas and change requests that need investigation go to a
  read-only Explorer. The main chat answers you and updates the Plan. Neither
  Explorer nor Reviewer writes code or Plan records, and neither runs tests.
- Calling Workflow allows it to commit accepted Steps and their Plan records,
  unless you or the project rules say otherwise. A new run needs a clean Git
  workspace. Workflow won't clean up or commit earlier work to get one.
- When Codex compacts the chat, Workflow carries on in the same chat from the
  Plan, Git and the actual results.
