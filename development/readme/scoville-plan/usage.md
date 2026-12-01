## How to use

```text
Use Scoville Plan to create an implementation plan for migrating the billing schema, including dependencies and acceptance criteria.
```

```text
Plan the billing migration in the repository so another session can carry out each step without this conversation.
```

State the result you want and the constraints that matter. Plan asks only when
an unknown would materially change the solution. It writes the records and
doesn't start agents to do the work. New Plans use the language of your task.

To correct a record, ask "Review and correct PLAN-0001". Without such a
request, Plan reads the records and changes nothing. On an explicit cleanup request Plan
shortens old Plans and Decisions and, if you ask for removal, deletes expired
or superseded Decisions. Plan deletes a file only when its contents are
committed or you approve.

The [authoring guide](scoville-plan/references/authoring.md) has the templates
if you write Plans by hand.
