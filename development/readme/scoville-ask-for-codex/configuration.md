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
