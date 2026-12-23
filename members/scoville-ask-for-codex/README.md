# Scoville Ask for Codex

If you want a second opinion on a patch, you can ask Astra, Sol, Opus or Fable
without leaving your Codex chat. Each adviser sees the same question and
the same evidence. None sees the others' answers.

Scoville measures chili heat. Ask adds a little heat to your assumptions.
Unanimous agreement is pleasant, but finding the missed problem is more useful.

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

## What it costs

Each adviser uses one agent and adds model usage and waiting time.
A useful question before asking three advisers is whether a disagreement
would change what you do next.

## How to use

```text
Use scoville-ask-for-codex to review this patch with Sol.
```

```text
Ask Fable and Claude independently how they would approach this problem, then return and compare their answers here.
```

Ask handles the consultation and necessary clarifications without asking you
to approve each exchange. Request a follow-up when you need one - native
agents keep their context, and Claude resumes its saved session.

## Install

Use Codex desktop with native agents and an internet connection. Ask
also needs Python 3.11 or later.

Use `gpt-6.2-sol` at medium reasoning effort or higher. Below that, steps get
skipped more often.

It comes with the suite. Install every Skill from
[the suite's packages](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/packages) - partial
installations aren't supported.

### Claude consultations

1. Install [Claude Code](https://code.claude.com/docs/en/setup) if needed and open a terminal.
2. Run `claude --version`. The `claude` preset requests `claude-opus-5-6` (Opus 5.6). Check [Claude Code’s changelog](https://code.claude.com/docs/en/changelog) for model support. For `fable` (Fable 5.2), you need **2.1.321 or later**. If your version lacks support, run `claude update`.
3. Run `claude auth login` and complete sign-in in your browser.
4. Run `claude auth status` to check that you are signed in.

If Ask later reports an expired session, repeat steps 3 and 4.

## Configuration

Ask reads the defaults from `config.default.json` next to `SKILL.md`.
Project settings go in the `ask` section of `.scoville/config.json` at
the project root. Use Scoville Setup to view or change them. An adviser
you name in a request applies only to that call.

The `sol` preset uses `gpt-6.2-sol` at `high`. This example selects Sol and Fable by default and changes only Sol's effort:

```json
{
  "ask": {
    "advisers": ["sol", "fable"],
    "presets": {"sol": {"effort": "medium"}}
  }
}
```

Ask keeps the default for each field you leave out. If you supply a list
of advisers, it replaces the entire default list. To add your own adviser,
specify the ID, route, exact model and reasoning effort under `advisers`.

By default, the `claude` settings limit each call to 10 USD and one hour.
Web tools are off.

## Limitations

Codex keeps the agent threads of earlier assignments, so longer Workflow runs
and Scoville Ask consultations can hit its agent limit. I recommend raising it to 256
in `~/.codex/config.toml`. Add the section if it's missing:

```toml
[agents]
max_concurrent_threads_per_session = 256
```

The [Codex configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference)
describes the setting. If an agent still fails to start, the affected operation
stops, reports the failure and keeps its progress for the next run.

## Background

In early versions, getting the answers back into the original chat
sometimes took more explaining than the question itself. You can now
follow up with the same adviser without starting the conversation again.

Read the [instructions the agent follows](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/packages/scoville-ask-for-codex/scoville-ask-for-codex/SKILL.md).
Sources: [Codex Skills](https://learn.chatgpt.com/docs/build-skills) and the
[Claude Code CLI reference](https://code.claude.com/docs/en/cli-reference).

## Developer links

[Source](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-ask-for-codex) | [Tests](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-ask-for-codex/development/tests) | [Notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-ask-for-codex/development/README.md)

## License

MIT. See [LICENSE](LICENSE).
