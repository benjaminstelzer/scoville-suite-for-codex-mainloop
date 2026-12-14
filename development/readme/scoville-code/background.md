## Background

With early versions of Code, a small fix could take an impressive amount
of work. The agent would add safeguards, run similar checks several times
and document the lot. It could still miss the case that failed.

I tested Code on 18 changes from real projects. Each contained a bug that
was fixed later. Claude Opus 5.5 found 15 of the 18 with Code and 11 without
it. `gpt-6.2-sol` found 11 to 12 with Code and 10 without it.

Read the [instructions the agent follows]({{ var: contract_url }}).
The [development notes]({{ include: suite.repository }}/blob/main/members/scoville-code/development/README.md)
have the test tables and the sources.
