## Background

Handoff grew out of real transfers that lost blockers, decisions and the
question of who owned the unfinished changes.

On one transfer task with 16 checkpoints, no run without Handoff met them all,
and every run with it did - `gpt-6.1-sol` in 4 of 4 runs, Claude Opus 5.5 in 3
of 3.

The [full instructions]({{ var: contract_url }}) are what the agent reads.
Sources: its predecessor Compact Handoff `v1.0.0`,
[Microsoft SkillOpt](https://github.com/microsoft/SkillOpt),
[SkillReducer](https://arxiv.org/abs/2603.29919v2), the
[Agent Skills specification](https://agentskills.io/specification) and
[OWASP LLM06](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/).
