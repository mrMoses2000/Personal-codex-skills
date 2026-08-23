---
name: llm-verifier-best-of-n
description: Generate or compare multiple plausible answers, plans, or agent trajectories and select the strongest with the llm-verifier Pivot Tournament. Use for consequential or genuinely ambiguous tasks where best-of-N quality justifies extra model calls; do not use for routine deterministic work or ordinary repository discovery.
---

# LLM Verifier: Best of N

Use `llm-verifier` as a decision layer over multiple candidates. The verifier
does not create candidates and does not prove correctness; it ranks the evidence
present in the candidate texts.

## Decide whether verification is worthwhile

Use this workflow when the user invokes it explicitly, supplies competing
candidates, or the task is consequential and has multiple plausible solutions.
Skip it for simple lookups, mechanical edits, deterministic transformations,
or tasks whose candidates cannot be evaluated from observable evidence.

Do not treat the repository's token-saving claim as savings versus one normal
answer. Pivot selection reduces verifier work relative to a full best-of-N
round robin, while candidate generation and verification still add total cost.

## Build the candidate set

- Use user-supplied candidates unchanged when provided.
- Otherwise create three meaningfully independent candidates by default. Vary
  the underlying approach, not just wording.
- For coding tasks, compare plans or isolated trajectories before modifying the
  shared worktree. Do not let multiple candidates concurrently edit the same
  files. Use isolated worktrees only when full patch candidates are genuinely
  needed and delegation is authorized.
- Make every candidate self-contained: proposed result, material assumptions,
  relevant observed command or test output, and unresolved limitations.
- Never fabricate empirical evidence. A candidate without verification output
  must say that it is unverified.

## Choose criteria

Use one to three narrow criteria that can be judged from the candidates. Prefer:

- task success and completeness;
- empirical support from observed outputs;
- adherence to explicit constraints and compatibility requirements.

Tell the verifier to trust raw evidence over a candidate's self-assessment.
Avoid criteria based on confidence, verbosity, trajectory length, or style
unless the task explicitly requires them.

## Run the tournament

Prepare a JSON payload and run [scripts/select_candidates.py](scripts/select_candidates.py).
Use `--estimate` first when cost matters. The payload format is:

```json
{
  "problem": "The exact task and acceptance criteria",
  "candidates": ["candidate A", "candidate B", "candidate C"],
  "criteria": {
    "Task success": "Does the candidate fully solve the task?",
    "Empirical support": "Is the result supported by observed evidence?"
  },
  "n_evaluations": 1,
  "pivots": 2,
  "seed": 0
}
```

The helper accepts the JSON file path or `-` for stdin:

```bash
python3 scripts/select_candidates.py payload.json --estimate
python3 scripts/select_candidates.py payload.json
```

Keep `n_evaluations=1` initially. Increase it only when selection stability is
worth the additional calls. Use `on_error="raise"`; do not silently turn failed
verifier requests into ties.

The helper first imports an installed `llm_verifier`. For this user's local
checkout it can also load the source from
`/Users/mosesvasilenko/llm-as-a-verifier`; override that location with
`LLM_VERIFIER_SOURCE` or `--source` if the repository moves.

The verifier backend must expose token-level logprobs. Credentials may come
from `DEEPSEEK_API_KEY`, `VERTEX_API_KEY`, or an OpenAI-compatible backend via
`OPENAI_BASE_URL` and `OPENAI_API_KEY`. Never print, copy, or commit secrets.
Do not make a paid live call merely because the skill matched implicitly:
proceed when the user explicitly requested this skill or external evaluation;
otherwise state the planned candidate count and estimated calls and obtain
authorization before the first live request.

## Use the result

- Inspect the ranking and scores; a narrow score margin is uncertainty, not a
  mandate to pretend the winner is clearly superior.
- For code work, implement the selected plan once, then run repository-native
  verification. A verifier score never replaces tests, builds, or direct checks.
- Return the selected result plus a concise rationale. Include scores, call
  count, token usage, or losing candidates only when useful or requested.
- If the verifier cannot run, report the missing backend, credentials, package,
  or evidence. Do not claim that a winner was verifier-selected.
