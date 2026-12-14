## How it works

- The agent starts with your project rules and the code that already does
  related work. Before adding a function, it checks whether you have one
  that does the job.
- It chooses the simplest solution that meets your requirements. A safeguard,
  an abstraction or an extra test needs a reason in this project. A local
  script and a payment service rarely need the same precautions.
- For a bug, the agent confirms the problem before fixing it and runs a test
  that covers the fix. If a failure could charge the wrong amount, grant
  access, lose data or compromise security, the agent must first see that
  test fail.
- If the host can start another agent, a fresh reviewer reads each change
  in behavior without seeing the author's reasoning.
- The agent names the test it ran, reports what it observed and tells you
  what it couldn't verify.

When you ask for a review, the agent applies the same checks to the patch.
For each finding, it shows you where the problem is, why it matters and
what to change.
