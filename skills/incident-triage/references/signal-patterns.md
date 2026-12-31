# Signal patterns

Starting points for hypotheses, not diagnoses.

| Pattern | Often suggests | Does not prove | Check next |
|---|---|---|---|
| Latency rises, then errors | Saturation: pool, threads, queue | Which resource, or why it filled | Utilization and wait time per pool |
| Errors jump instantly | Deploy, config, credential, certificate, or hard dependency failure | That the latest deploy did it | Errors split by version and by dependency |
| p99 rises, p50 flat | A slow subset: shard, tenant, host, or code path | A global slowdown | Latency split by host, tenant, and endpoint |
| Traffic falls, error rate normal | Failure upstream: DNS, load balancer, client, network | That the service is healthy | Request counts at each hop from the edge |
| One zone or region affected | Local infrastructure or a partial rollout | That other regions are safe | Version and config differences between regions |
| Sawtooth memory with restarts | Leak or undersized limit | Which allocation is responsible | Restart reasons, heap growth against traffic |
| Repeats at a fixed time | Scheduled job, batch load, or expiry | That today's instance has the same trigger | Job schedule against onset |
| Retries climb with errors | Retry amplification | That retries started it | Retry ratio, first-attempt success rate |
| Everything looks fine, users report failure | Missing telemetry or an unmeasured path | That users are wrong | Synthetic or client-side check of the reported path |
| Many services alert together | Shared dependency | That the loudest service is at fault | Dependency graph, earliest onset |

## Timing traps
- Alert time is onset plus the evaluation window plus notification delay.
- Aggregation hides onset: a 5-minute average blurs a 1-minute spike.
- Dashboards may render in local time while logs use UTC.
- A gradual rollout starts causing harm some time after the deploy begins.
- Missing data may be drawn as zero.
