## Background

The study "Why is AI-generated language so hard to understand?" by Thomas
Hikaru Clark, Matias B. Martin and Kyle Mahowald
([arXiv 2610.29162](https://arxiv.org/abs/2610.29162)) counts the habits that
make the text of current models hard to read. Anthropic's guides for
[Claude Fable 5.1](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1#writing-density)
and [Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)
and OpenAI's [guide for GPT-6.2](https://developers.openai.com/api/docs/guides/latest-model)
say what to tell the models. The aim of Clear Prose, Claudish to English, takes its name from gvzdv's plugin [claudish-to-english](https://github.com/gvzdv/claudish-to-english). The plugin has a second model rewrite each
answer, where Clear Prose changes what the model writes in the first place.

In a blind check of advice conversations, the judging models Claude Opus 4.6, Claude Opus 5.5 and Claude Fable 5.2 counted the
hard-to-read constructions per 100 words: 0.40 without the Skill and 0.13 with
it for Claude Opus 5.5, 0.53 and 0.22 for Claude Fable 5.2, 0.17 and 0.09 for
GPT-6.2 Sol, and 0.31 and 0.08 for GPT-6.2 Astra.

The [full instructions]({{ var: contract_url }}) are what the agent reads.
The [development notes]({{ include: suite.repository }}/blob/main/members/scoville-clear-prose/development/README.md)
have the test tables and all sources.
