## Background

The Skill follows the study "Why is AI-generated language so hard to
understand?" by Clark, Martin and Mahowald
([arXiv 2610.29162](https://arxiv.org/abs/2610.29162v1)) and Anthropic's note
on writing density in its prompting guide for Claude Fable 5.1.

In a blind check of seven writing tasks, from a team update to a page of a
novel, three judging models counted these constructions per text: 2.3 without
the Skill and 1.0 with it for Claude Opus 5.5, 2.6 and 0.6 for Claude Fable 5.2,
and 0.9 and 0.6 for GPT-6.2 Sol.

The [full instructions]({{ var: contract_url }}) are what the agent reads.
The [development notes]({{ include: suite.repository }}/blob/main/members/scoville-clear-prose/development/README.md)
have the test tables and the sources.
