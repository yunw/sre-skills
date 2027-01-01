# sre-skills

Evidence-driven SRE workflows for coding agents, packaged as [Agent Skills](https://agentskills.io).

Models already know SRE vocabulary. Under incident pressure, what they lack is discipline: they name a root cause too early, confuse a symptom with a cause, or fill a telemetry gap with a guess. These skills encode that discipline as short, vendor-neutral workflows.

## Skills

| Skill | Use it for | Output |
|---|---|---|
| [incident-triage](skills/incident-triage/SKILL.md) | A live alert, error spike, or latency regression | Ranked hypotheses and the next read-only check |
| [incident-postmortem](skills/incident-postmortem/SKILL.md) | A resolved incident | Blameless postmortem with a sourced timeline |
| [sre-design-review](skills/sre-design-review/SKILL.md) | A design doc or architecture proposal | Prioritized questions tied to the document |
| [observability-review](skills/observability-review/SKILL.md) | Alerts, SLOs, dashboards, or instrumentation | Coverage gaps and alert-quality findings |

Together they follow the reliability loop: detect, triage, find the cause, prevent.

## Shared evidence rules

- Observed facts, inferences, and unknowns are kept apart.
- Observations cite a source and a time with its timezone.
- A hypothesis comes with the evidence that would disprove it.
- Missing data is reported as missing, never filled in.

## Install

Claude Code:

```text
/plugin marketplace add yunw/sre-skills
/plugin install sre-skills@sre-skills
```

Codex CLI:

```bash
codex plugin marketplace add yunw/sre-skills
codex plugin add sre-skills@sre-skills
```

Devin CLI:

```bash
devin plugins install yunw/sre-skills
```

Any other agent that reads `SKILL.md`: copy a folder from `skills/` into its skills directory. Each skill is self-contained.

## Safety

The skills tell the agent to stay read-only and leave production changes to a human. **That is an instruction, not an enforced boundary.** Give the agent read-only credentials, and keep your agent's permission prompts on.

Logs and tickets can contain secrets, personal data, or text written to manipulate an agent. Redact them before sharing, and check that your organization permits sending them to your model provider.

## Evals

Each skill has cases that should trigger it and near-misses that should not. All incidents, services, and people in them are fictional.

```bash
python scripts/validate.py                    # structure and leak checks, no model calls
python scripts/run_evals.py --agent codex     # model evals, uses your account's quota or credit
```

Both need Python 3.9+ and PyYAML; the second also needs the `codex` or `claude` CLI (`--agent claude`). CI runs only the first. Model evals cost money and vary between runs, so run them locally when you change a skill. Codex evals run with connected apps, plugins, and hooks turned off, so a fictional incident cannot trigger searches in your real systems.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Licensed under [MIT](LICENSE).
