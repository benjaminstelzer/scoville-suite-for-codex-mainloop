# Check a new explanatory article or personal essay

Keep the original. Measure each language separately. Use private temporary UTF-8 files outside the Skill. Run the commands with the bundled script's actual path and the paths of your files. Use `--lang en` for English.

1. Measure the complete draft with `python -X utf8 scripts/rhythm.py draft.md --lang de`. If the status is `review`, take one marked passage from `passages` and read it in context. With `no_flag`, `no_prose` or `too_little_context`, skip the alternative and do the final check. The last two statuses mean there was no suitable passage to measure.
2. Write one alternative for that passage. Try joining parts of one thought or giving a point its own sentence. Keep the paragraph breaks, voice, facts, conditions, uncertainty and quotations. Change nothing else in the comparison draft.
3. Measure both passages with `python -X utf8 scripts/rhythm.py original-passage.md --lang de --compare alternative-passage.md`. Repeat with the two complete texts in the same order, `draft.md` and `revised.md`.
4. Compare the sentence lengths, `sd` (spread in words), `cv` (spread divided by mean length), `adjacent_gap` (mean change between sentences) and `longest`. Check where a sentence boundary moved. Can the reader still tell who acts, which condition applies and how the steps follow? Check the exact claims against the brief. Keep the original if the change obscures a step, distorts the voice or has no clear benefit. A flag can vanish just because fewer sentences remain. Neither a score nor an archive value is a target.

**When the host measures.** Without shell access, a host can run the same local commands. Return the requested draft, then use the host's measured passage and revision request for step 2. Return the requested alternative for the host to compare. Use its actual figures for step 4. If neither side can measure, report the limitation separately and make no claim about the numbers.

**Final check.** Verify the finished text against the brief, sources and requested length and format. Keep quotations, names, figures, identifiers and notation exact. Correct any mismatch and check again. For a requested comparison, give the measured changes for passage and text and the specific wording and facts behind the decision. Keep diagnostics out of the article or essay.

For local execution, follow [Python discovery](python-discovery.md).

## Runtime helpers

Use the bundled helpers for their operations. Read their invocation instructions,
not their source, unless diagnosing a failure. They require Python 3.11+.
When Python discovery finds no suitable interpreter, a script or dependency is
missing, or a helper reports an error its operation's instructions do not
resolve, stop the affected operation and report the cause, with the
helper's diagnostic where there is one. Never do a helper's work by hand.

Helpers: `scripts/rhythm.py`.
