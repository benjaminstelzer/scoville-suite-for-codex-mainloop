## Background

Code grew from engineering work in large, evolving projects. Early versions
could turn a small change into a ritual: extra safeguards, repeated checks and
elaborate proof that added little to the result. The useful shift was toward
the actual problem, a maintainable solution and tests that protect real
behavior.

In a review of 18 real changes that each hid a defect, Claude Opus 5.5 found 15
with Code and 11 without, and `gpt-6.2-sol` found 11 to 12 with Code and 10
without.

The [full instructions]({{ var: contract_url }}) are what the agent reads.
The [development notes]({{ include: suite.repository }}/blob/main/members/scoville-code/development/README.md)
have the test tables and the sources.
