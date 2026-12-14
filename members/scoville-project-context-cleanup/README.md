# Scoville Project Context Cleanup

“Always regenerate the files” is a nice short rule. If the original said
“only when the schema changes,” you now have a different rule.

Use Project Context Cleanup to add or revise instructions in
`AGENTS.md` and project information in
`PROJECT_INDEX.md`. It keeps passages that already say what you mean.

The Scoville scale tells you how hot a chili is. A line count tells you
very little about how useful your project instructions are.

## How it works

- The agent reads the existing rules and checks for conflicts and duplicates.
  If you name specific files, it limits the edits to those files.
- It keeps each condition and exception with the rule it qualifies. That
  includes who has permission to act, which safeguards apply and why they
  matter.
- If a choice would change the meaning, the agent asks you first.

## How to use

```text
Add this to the project rules: edit schemas/ and regenerate docs/generated/.
```

You can also name `AGENTS.md` or `PROJECT_INDEX.md` directly, or
name the Skill in your request. For a clear project-wide request at a known
project root, it creates a missing `AGENTS.md`. If `PROJECT_INDEX.md` is
missing, use Scoville Plan to create it. Mentioning a file or editing a
README doesn't start a cleanup.

## Install

Context Cleanup needs Python 3.11+ for its bundled helper. It comes with the suite and has no repository of its own. Install the suite for your host from [its packages](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/packages).

Use `gpt-6.2-sol` at medium reasoning effort or higher. Below that, steps get
skipped more often.

## Background

Edits to project rules kept losing exceptions, and links that replaced a rule's
text didn't carry the full rule. Brevity only helps when the meaning survives. The
[full instructions](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/packages/scoville-project-context-cleanup/scoville-project-context-cleanup/SKILL.md) are what the agent reads.

Sources: [OpenAI's Skills and AGENTS.md guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra),
Anthropic on [context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents),
the [AGENTS.md format](https://agents.md/) and two studies on context files,
[AGENTbench](https://arxiv.org/abs/2602.11988) and an
[efficiency study](https://arxiv.org/abs/2601.20404).

## Developer links

[Source](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-project-context-cleanup) | [Tests](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/development/tests/test_build_suite.py) | [Notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-project-context-cleanup/development/README.md)

## License

MIT. See [LICENSE](LICENSE).
