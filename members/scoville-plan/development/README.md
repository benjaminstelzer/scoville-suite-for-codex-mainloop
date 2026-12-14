# Development

When I come back to a project, I want to know what I'm working on,
what we've decided and what's left. Recording progress on each Step made
it easier to pick up the work. In the Viewer, repeating every detail in
the header made it harder to find the next Step.

The [source](../scoville-plan/) and tests live in the suite. Install the built package.

From this member directory, run `python -B -m unittest discover -s development/tests`.

The independent [Plan Viewer](https://github.com/benjaminstelzer/scoville-plan-viewer) owns application development, native builds and downloads. For changes to the Step progress code in `select_context.py`, run the Viewer's `scripts/check_plan_compatibility.py` against the changed Plan package and the `development/tests/fixtures/valid-profile` fixture.
