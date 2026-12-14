## How it works

Choose the advisers for this request or use your project settings. Ask
starts native Codex agents or contacts Claude through the Claude Code CLI.
Each adviser starts with fresh context.

- For a review, you get each adviser's findings separately.
- For a general question, Ask can combine the answers.
- If an adviser fails to start or doesn't answer, Ask tells you which one.
  It won't substitute another model.

Advisers may read the code. They may not edit files or run tests.
For native agents, this is an instruction that Codex doesn't enforce.
Claude gets Read, Grep and Glob. It gets web access only if you request it
or enable `claude.web_tools`.

For code reviews, advisers use Scoville Code and Scoville UI if you've
installed them alongside Ask.
