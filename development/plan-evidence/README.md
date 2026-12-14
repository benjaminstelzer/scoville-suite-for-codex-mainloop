# Reading the archived results

For each Work Item, start with the final report. The archive also keeps
the final Skill checks, reviews and follow-up tests. The completed Plans
and Decisions record what changed, which fixes were confirmed, which checks
failed at the time and what remained unverified.

## Why some links no longer resolve

On 7 October 2026, the project owner asked to keep the final results and
remove individual JSON files from test runs, intermediate reviews, package
copies and old builds. The reports still refer to the Plans, Decisions and
raw data available when the work took place.

If you have the original local history, you can read an individual file
without restoring the entire archive. Replace `<file>` with its path
relative to this directory.

```text
git show ebabd5b7083b8bf932c42442c3d1e452e44647ad:development/plan-evidence/<file>
```

## Release records

In the original workspace, `state/scoville-release-2026-10-07/` holds the
repository commits, links to GitHub Actions and checksums for the downloads.
The current build lives in `skills/temp/release/`. These are local workspace
paths. The cleanup left the Skill and helper sources and their tests intact.
