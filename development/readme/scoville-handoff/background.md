## Background

A summary can tell you exactly what changed and still leave out the one
thing you need to know before continuing. Who owns the unfinished edits?
Is the next step waiting for a decision?

I tested one handoff task with 16 checkpoints. Without Handoff, no run met
all 16. With it, `gpt-6.1-sol` met all 16 in four out of four runs and
Claude Opus 5.5 in three out of three.

Read the [instructions the agent follows]({{ var: contract_url }}).
Sources: its predecessor Compact Handoff `v1.0.0`,
[Microsoft SkillOpt](https://github.com/microsoft/SkillOpt),
[SkillReducer](https://arxiv.org/abs/2603.29919v2), the
[Agent Skills specification](https://agentskills.io/specification) and
[OWASP LLM06](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/).
