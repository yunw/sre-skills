---
name: sre-design-review
description: Reviews a system design or architecture proposal for production reliability and returns prioritized questions tied to the document. Use when the user shares a design doc, RFC, or architecture diagram and wants reliability feedback, review questions, or a check of whether a concern is already answered. Do not use for line-level code review or for tuning existing alerts.
---

# SRE Design Review

## When to use
A design exists in writing or as a diagram, and there is still time to change it.

## Inputs
- The document or diagram
- Stage: early idea, pre-build, or pre-launch
- Expected load, availability target, and data criticality, if known

If the stage is not given, infer it and say so. Early designs need questions about direction; pre-launch designs need questions about readiness.

## Workflow
1. **Summarize the design in two or three sentences,** including its critical user path. If you cannot, that is the first finding.
2. **Extract explicit claims.** "Zero data loss", "highly available", and "real time" each need a number, a mechanism, and a measurement.
3. **Walk the critical path.** For each dependency ask: what happens when it is slow, down, or wrong? Slow is usually worse than down.
4. **Apply [references/checklist.md](references/checklist.md).** Use only the areas that matter for this design.
5. **Classify each finding.**
   - *Contradiction:* two parts of the design cannot both be true
   - *Gap:* the document does not address it
   - *Untested assumption:* stated, with no supporting evidence
6. **Prioritize.** Rank by impact and by how expensive the decision is to reverse later. Lead with the top three.

## Stop conditions
- **Diagram and text disagree:** report the mismatch; do not choose one silently.
- **The document is too thin to review:** return the few questions that must be answered first, not a full checklist.
- **Asked "is this answered?":** reply yes, partially, or no first, then cite the passage and state what remains open.

## Output
```markdown
**Design as understood:** <two or three sentences>
**Done well:** <specific strengths>

### Top 3
1. **<Question>** [Contradiction | Gap | Untested assumption]
   - Document says: "<quote>" (<section>), or "Not addressed"
   - Why it matters: <concrete failure scenario>
   - A good answer includes: <number, mechanism, or test>

### Other questions
<same format, shorter>

### Assumptions made in this review
```

## Related skills
For a measurement gap, optionally hand off to `observability-review`: scope, evidence (design section), finding, unknowns, next check. A proposed signal is not an implemented one.

## Guardrails
- Tie every question to a quote, a section, or an explicit "not addressed".
- Do not invent components, traffic figures, or requirements.
- Keep design intent separate from tested behavior: "designed for failover" is not "failover tested".
- Match rigor to stakes. An internal tool does not need multi-region failover.
- Ask questions before prescribing solutions; the authors have context you lack.
