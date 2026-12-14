# Scoville Skillwriter

If you have to remind an agent of the same thing on every project, it
may be worth writing a Skill. Sometimes a few lines in a reusable prompt
will do.

Scoville Skillwriter helps you write or review either one. In a revision,
it looks for rules you can combine and checks what would get lost if you
removed one.

Scoville measures chili heat. Another warning in every paragraph is a
bit much, even for me.

## How it works

By default, Skillwriter writes for Claude Opus 5.5, Claude Fable 5.1+,
GPT-6.1 Sol+ and GPT-6 Astra+.

- A review leaves the files untouched. You can see which findings came
  from reading the instructions and which came from watching a model
  use them.
- When you approve a revision, the agent keeps the original for comparison.
  It preserves the goal, when the Skill should run, what it's allowed to do
  and how to check the result. It asks before making a material change
  outside the scope you approved.
- Your host's Skill Creator handles the package structure and checks the
  format. A standalone prompt doesn't need that step.

## How to use

Ask it to write, simplify or review a Skill or a reusable prompt:

```text
Use Scoville Skillwriter to review this Skill for repetition and unclear activation. Report findings without editing.
```

## Install

To work on a Skill, the agent needs file access and OpenAI's Skill Creator
in Codex. For a standalone prompt, you can skip Skill Creator.

Use `gpt-6.2-sol` at medium reasoning effort or higher. Below that, steps get
skipped more often.

It comes with the suite. Install every Skill from
[the suite's packages](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/packages) - partial
installations aren't supported.

## Background

When an agent ignored a rule, adding a second explanation was easy.
After a few rounds of that, the same instruction appeared in several
places and it was harder to tell when it applied.

Read the [instructions the agent follows](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/packages/scoville-skillwriter/scoville-skillwriter/SKILL.md).
Its [sources](scoville-skillwriter/references/sources-and-evaluation.md) list
what the writing rules build on.

## Developer links

[Source](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-skillwriter) | [Tests](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/development/tests/test_build_suite.py) | [Notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-skillwriter/development/README.md)

## License

MIT. See [LICENSE](LICENSE).
