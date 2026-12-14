# Scoville UI

A screenshot can tell you whether the Save button is in the right place.
Try reaching it with the keyboard. Now try saving a form with a missing
field. Where does the focus go? Can you tell what needs fixing?

Scoville UI helps an agent build and review interfaces with the framework
and design system you already use. For WordPress admin pages that a plugin
adds, it also covers Core components and WordPress conventions.

Scoville measures chili heat. UI aims for a sharper interface without making
the user sweat.

## How it works

The agent starts with the task people need to complete. It uses the
project's existing controls and wording and keeps an approved design intact.

- For spacing, the agent measures the gap. For appearance, it opens the
  page. For behavior, it tries the interaction. A check on one screen
  tells you about that screen.
- Depending on the task, it checks layout at different widths and zoom
  levels, reading order, contrast, focus, keyboard and touch input,
  and how people recover from errors.
- On WordPress screens that the plugin doesn't own, it looks for the
  extension point WordPress provides, such as a Block Editor panel or a
  metabox.
- It keeps a one-off styling change local and reviews new or changed code
  for simplicity and maintainability.

If you ask for an audit, the agent reports what it found and leaves the
files alone.

## What it costs

Inspecting the rendered interface and checking interactions take tokens and time. They catch
problems the source alone can't show.

## How to use

```text
Use Scoville UI to implement this settings screen with the existing component system. Cover its states and verify the rendered interactions.
```

```text
Audit the checkout interface for keyboard use, responsive behavior, accessibility and error recovery. Report findings without changing files.
```

## Install

It needs the project's framework tools and
Python 3.11+ for its bundled helper. Rendered checks need an interface the
agent can open and operate.

Use `gpt-6.2-sol` at medium reasoning effort or higher. Below that, steps get
skipped more often.

It comes with the suite. Install every Skill from
[the suite's packages](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/packages) - partial
installations aren't supported.

## Background

Spacing and alignment problems kept turning up in my projects, including
WordPress admin pages. Reading the code didn't always reveal them. Even
after checking the interface myself, I still need the people who use it
to tell me where they get stuck.

I used 22 interface defects from those projects to test UI. Claude Opus 5.5
found 12 with the Skill and 10 without it. `gpt-6.2-sol` found 9 with the
Skill and 6 to 7 without it.

Read the [instructions the agent follows](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/packages/scoville-ui/scoville-ui/SKILL.md). The
working rules are in the Skill itself, so routine UI changes don't need web
research. The [development notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-ui/development/README.md)
list the design systems and guidelines these rules come from.

## Developer links

[Source](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/tree/main/members/scoville-ui) | [Tests](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/development/tests/test_build_suite.py) | [Notes](https://github.com/benjaminstelzer/scoville-suite-for-codex-mainloop/blob/main/members/scoville-ui/development/README.md)

## License

MIT. See [LICENSE](LICENSE).
