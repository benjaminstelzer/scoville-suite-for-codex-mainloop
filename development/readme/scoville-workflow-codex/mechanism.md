## How it works

```mermaid
flowchart TD
  start["You call $scoville-workflow-for-codex"] --> ready{"Does your chat run the configured model? For a new run: is the Git workspace clean?"}
  ready -->|No| stop["Workflow doesn't start coding and says what is missing"]
  ready -->|Yes| step["Main chat implements the next Step and runs its checks"]
  step --> review["A fresh Reviewer checks any changes"]
  review -->|Defect| step
  review -->|Pass| commit["Commit the Step and the Plan"]
  commit --> more{"More Steps?"}
  more -->|Yes| step
  more -->|No| closure["For multiple Steps, a fresh Reviewer checks the whole Work Item"]
  closure -->|Defect| step
  closure -->|Pass| done["Close the Work Item and continue"]
```

- The main agent follows the Steps as written. It plans, writes code,
  runs checks and commits the work in your current chat.
- Each Reviewer starts fresh and has read-only instructions. For a Work
  Item with one Step, the same review covers the acceptance criteria.
  For several Steps, another Reviewer checks the result as a whole.
- Questions, ideas and change requests that need investigation go to a
  read-only Explorer. The main chat answers you and updates the Plan. Neither
  Explorer nor Reviewer writes code or Plan records, and neither runs tests.
- Calling Workflow allows it to commit accepted Steps and their Plan records,
  unless you or the project rules say otherwise. A new run needs a clean Git
  workspace. Workflow won't clean up or commit earlier work to get one.
- When Codex compacts the chat, Workflow carries on in the same chat from the
  Plan, Git and the actual results.
