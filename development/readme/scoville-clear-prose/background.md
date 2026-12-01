## Background

The study "Why is AI-generated language so hard to understand?" by Clark,
Martin and Mahowald ([arXiv 2610.29162](https://arxiv.org/abs/2610.29162))
counts the habits that make the text of current models hard to read. The aim,
Claudish to English, takes its name from gvzdv's plugin
[claudish-to-english](https://github.com/gvzdv/claudish-to-english), which has a
second model rewrite each answer. Clear Prose changes what the model writes in
the first place.

In a blind check of advice conversations, the judging models Claude Opus 4.6,
Claude Opus 5.5 and Claude Fable 5.2 counted the hard-to-read constructions per
100 words: 0.40 without the Skill and 0.13 with it for Claude Opus 5.5, 0.53
and 0.22 for Claude Fable 5.2, 0.17 and 0.09 for GPT-6.2 Sol, and 0.31 and 0.08
for GPT-6.2 Astra.

The [full instructions]({{ var: contract_url }}) are what the agent reads. The
[development notes]({{ include: suite.repository }}/blob/main/members/scoville-clear-prose/development/README.md)
have the test tables and all sources, including the guides by Anthropic and
OpenAI.
