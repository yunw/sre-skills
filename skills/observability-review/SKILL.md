---
name: observability-review
description: Reviews alerts, SLOs, dashboards, and instrumentation to find blind spots, noisy or unactionable alerts, and SLOs that do not reflect user experience. Use when the user wants to reduce alert fatigue, define SLIs or SLOs, design burn-rate alerts, or assess telemetry coverage. Do not use to diagnose an alert that is firing now.
---

# Observability Review

## When to use
The question is about the quality of the signals, not the current state of the system. If something is broken now, triage comes first.

## Inputs
- Service purpose, critical user journeys, and dependencies
- Alert definitions, SLOs, dashboards, or instrumentation code
- Alert history, if available: fired, acted on, auto-resolved
- Recent incidents and how each was detected

## Workflow
1. **Start from user journeys, not from existing telemetry.** List the few things users must be able to do. Reviewing only what exists hides what is missing.
2. **Map coverage.** For each journey: which signal shows it failing, where it is measured, and what sits outside that point. A server cannot count requests that never reached it.
3. **Test each paging alert.** It should pass all four:
   - *Impact:* users are affected or soon will be
   - *Urgent:* it cannot wait until working hours
   - *Actionable:* a human can do something specific
   - *Owned:* it has an owner and a runbook

   Otherwise recommend ticket, dashboard, or delete.
4. **Check SLO quality.** An SLI is good events divided by valid events. Confirm both definitions, the measurement point, the window, and the exclusions.
5. **Check diagnosis.** Once paged, can a responder go from symptom to failing component? Look for shared trace or request IDs, version labels, and change markers.
6. **Check the failure modes of the telemetry.** What happens on missing data, a dead exporter, or low traffic? Silence must not look healthy.
7. **Check cost and risk.** Flag unbounded label cardinality, unused high-volume logs, and secrets or personal data in telemetry.
8. **Prioritize.** Fix blind spots on critical journeys first, then noisy pages, then diagnosis, then cost.

See [references/slo-alerting.md](references/slo-alerting.md) for burn-rate math and low-traffic handling.

## Stop conditions
- **No alert history:** review design only. Do not call an alert noisy without data; say it is at risk of noise and why.
- **No user journeys given:** propose them, label them as assumptions, and ask for confirmation.
- **Deleting an alert:** first show what else detects that failure. If nothing does, replace it before removing it.

## Output
```markdown
**Verdict:** <one sentence: would this detect a user-facing failure, and could a responder act on it?>

### Coverage
| User journey | Detecting signal | Measured at | Blind spot |

### Alerts
| Alert | Decision (page / ticket / dashboard / delete) | Reason | Change |

### SLOs
| SLI (good / valid) | Target and window | Issue | Recommendation |

### Top changes
1. <change, the failure it would catch, and how to test it>

### Assumptions and missing data
```

## Related skills
To verify coverage in a specific run, optionally hand off to `observability-driven-evaluation`: scope, evidence, finding (coverage gap), unknowns, next check (expected signal and acceptance criterion).

## Guardrails
- Do not invent thresholds. Derive them from an SLO or historical data, or mark them as placeholders to calibrate.
- Do not recommend more alerts by default. Each new page needs a failure that nothing else catches.
- CPU, memory, and disk are causes, not user symptoms. Page on them only when exhaustion is imminent and someone can act.
- Do not apply configuration changes. Provide them for review.
