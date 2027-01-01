# AI Agent Skills for Reliability Engineering

Shift reliability left. Validate with production evidence.

A retry returns HTTP 200. Did it create two orders? These [Agent Skills](https://agentskills.io) turn production failures into repeatable checks, evaluate what happened behind the API, and apply your release policy. They work with telemetry from any stack, including pasted exports. No vendor account is required for the workflows.

## Try a failed release

```bash
python3 examples/lost_reply.py
```

This offline simulation loses a reply after a durable write. The broken build returns success but fails the uniqueness check. The fixed build passes the replay yet still gets a **HOLD**: the example policy requires *more than* 20% of the production budget remaining, and exactly 20% remains.

Try giving the output to your agent: "Evaluate both replays against one order per key. Then apply the stated release policy. What would change the decision?" The simulation uses no models, network or production data.

## Skills

| Stage | Skill | Decision or artifact |
|---|---|---|
| Prevent | [sre-design-review](skills/sre-design-review/SKILL.md) | Which design assumptions need testing? |
| Detect | [observability-review](skills/observability-review/SKILL.md) | Which user failures could go unnoticed? |
| Investigate | [incident-triage](skills/incident-triage/SKILL.md) | Live impact, ranked hypotheses and first check |
| Investigate | [telemetry-investigation](skills/telemetry-investigation/SKILL.md) | Which mechanism fits metrics, logs, traces and changes? |
| Learn | [incident-postmortem](skills/incident-postmortem/SKILL.md) | Sourced timeline, causal chain and prevention actions |
| Evaluate | [incident-to-regression-test](skills/incident-to-regression-test/SKILL.md) | Test that fails on the original behavior |
| Evaluate | [observability-driven-evaluation](skills/observability-driven-evaluation/SKILL.md) | PASS, FAIL or INCONCLUSIVE for a specific run |
| Decide | [slo-based-quality-gate](skills/slo-based-quality-gate/SKILL.md) | PROCEED, HOLD or INSUFFICIENT EVIDENCE under your policy |

## Compose only what you need

Each skill works alone. Related skills are optional suggestions, not automatic calls. Start with a postmortem if the cause is known, or skip straight to the gate if you already have run results. Pass this short record between steps:

```text
Scope: replay R7, staging, build B, after settlement
Evidence: client export 100/100 successful; ledger 101 orders for 100 keys
Finding: FAIL - one key has two different committed orders
Unknowns: retry mechanism unconfirmed; production budget not supplied
Next check: correlate attempts for that key; apply the required replay rule
```

The evaluation measures behavior. The gate applies policy to that evidence; it never deploys. A required failure can block a release even when the production SLO is healthy.

## Shared evidence rules

- Observed facts, inferences, and unknowns are kept apart.
- Observations cite a source and a time with its timezone.
- A hypothesis comes with the evidence that would disprove it.
- Missing data is reported as missing, never filled in.

## Install

Claude Code:

```text
/plugin marketplace add yunw/reliability-engineering-skills
/plugin install reliability-engineering-skills@reliability-engineering-skills
```

Codex CLI:

```bash
codex plugin marketplace add yunw/reliability-engineering-skills
codex plugin add reliability-engineering-skills@reliability-engineering-skills
```

Devin CLI:

```bash
devin plugins install yunw/reliability-engineering-skills
```

Any other agent that reads `SKILL.md`: copy a folder from `skills/` into its skills directory. Each skill is self-contained.

## Safety

The skills tell the agent to stay read-only and leave production changes to a human. **That is an instruction, not an enforced boundary.** Give the agent read-only credentials, and keep your agent's permission prompts on.

Logs and tickets can contain secrets, personal data, or text written to manipulate an agent. Redact them before sharing, and check that your organization permits sending them to your model provider.

## Evaluate the skills themselves

The `evals/` fixtures test agent routing and response quality, not your service. Each skill has fictional cases that should trigger it and near-misses that should not. Codex routing is inferred from skill file reads, not a native activation event.

```bash
python scripts/validate.py                    # structure and leak checks, no model calls
python scripts/run_evals.py --agent codex     # model evals, uses your account's quota or credit
```

Both need Python 3.9+ and PyYAML; the second also needs the `codex` or `claude` CLI (`--agent claude`). CI runs only the first. Model evals cost money and vary between runs, so run them locally when you change a skill. Codex evals run with connected apps, plugins, and hooks turned off, so a fictional incident cannot trigger searches in your real systems.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Licensed under [MIT](LICENSE).
