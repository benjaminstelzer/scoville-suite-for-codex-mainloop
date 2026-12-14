## Background

Clark, Martin and Mahowald counted several habits that can make English
model output harder to read in [“Why is AI-generated language so hard to
understand?”](https://arxiv.org/abs/2610.29162). The study looked at English.
I also use the ideas in German. The phrase “Claudish to English” comes
from gvzdv's [plugin](https://github.com/gvzdv/claudish-to-english), which
uses a second model to rewrite each answer. I wanted to see how much the
first model could improve its own draft.

In a blind comparison of advice conversations using an earlier version, Claude Opus 4.6, Claude
Opus 5.5 and Claude Fable 5.2 counted fewer of these constructions with
Clear Prose for each of the four models tested. The development notes
give the results for Claude Opus 5.5, Claude Fable 5.2, GPT-6.2 Sol and
GPT-6.2 Astra. These counts don't tell us how much a reader understood.

Read the [instructions the agent follows]({{ var: contract_url }}). The
[development notes]({{ include: suite.repository }}/blob/main/members/scoville-clear-prose/development/README.md)
have the test tables and all sources, including the guides by Anthropic and
OpenAI.

Where a writing example includes a Creative Commons excerpt, the source
and license appear with it. That license still applies to the excerpt.
The MIT license below covers the rest of the Skill.
