# Reliability review checklist

Choose what fits the design. Do not paste the whole list into a review.

**Objectives**
- What are the SLIs, SLOs, and measurement points? Who agreed to them?
- Does the target fit the dependencies? Hard serial dependencies multiply: three at 99.9% give about 99.7%.

**Failure and blast radius**
- What are the single points of failure, including DNS, identity, config, and control planes?
- Are timeouts, bounded retries with jitter, and load shedding defined?
- What does the user see when each dependency fails?
- Is isolation between regions, cells, or tenants tested, or only designed?

**Data**
- What are the RPO and RTO, and does the replication mode meet them? Asynchronous replication cannot promise zero loss on failover.
- Are operations idempotent? Where can duplicates or reordering occur?
- How are lost or divergent records detected and reconciled?
- When was a restore last tested? A backup is not evidence of a restore.

**Capacity**
- What is the peak load, the growth assumption, and the first bottleneck?
- What happens at twice the expected peak? Which quotas apply?
- Can the system recover from a cold cache or a full queue?

**Change and migration**
- How is a bad release detected and reversed? How long does that take?
- Are schema changes compatible with both old and new code?
- What measurable criteria trigger cutover? After cutover, where do new writes go on rollback?

**Operations**
- Who is on call, and did they agree to it?
- Which alerts and runbooks exist at launch?
- Can an operator answer "is it broken, and for whom?" from telemetry?

**Security and cost**
- Are authentication and authorization addressed separately?
- How are credentials rotated without downtime?
- What drives cost, and what happens to it during a retry storm or dual running?
