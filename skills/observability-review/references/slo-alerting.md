# SLO alerting reference

## Error budget
Budget = 1 - SLO. Over 30 days, full-outage equivalent:

| SLO | Budget |
|---|---|
| 99% | 7.2 hours |
| 99.9% | 43.2 minutes |
| 99.95% | 21.6 minutes |
| 99.99% | 4.3 minutes |

At 99.99%, a human response alone can spend the budget. That target needs automated mitigation.

## Burn rate
Burn rate = observed error ratio / (1 - SLO). A rate of 1 spends the budget exactly over the full window.

Budget spent = burn rate x alert window / SLO window.

Common starting points for a 30-day window:

| Action | Long window | Short window | Burn rate | Budget spent |
|---|---|---|---|---|
| Page | 1 hour | 5 minutes | 14.4 | 2% |
| Page | 6 hours | 30 minutes | 6 | 5% |
| Ticket | 3 days | 6 hours | 1 | 10% |

Require both windows to exceed the rate. The long window shows the problem is significant; the short window shows it is still happening and lets the alert clear quickly.

For a 99.9% SLO, a burn rate of 14.4 is an error ratio of 1.44%. Recalculate for other targets. At low SLOs a high burn rate can be unreachable: at 90%, a total outage burns at only 10.

Source: Google, *The Site Reliability Workbook*, "Alerting on SLOs".

## Low traffic
With 10 requests per hour, one failure is a 10% error ratio. Options:
- Add synthetic requests, reported separately from real traffic
- Combine related services or lengthen the window
- Require a minimum number of failures
- Accept a ticket instead of a page

## Measurement points
| Point | Sees | Misses |
|---|---|---|
| Client | Real experience | Clients that cannot report |
| Synthetic probe | Reachability, low-traffic paths | Problems specific to real users or data |
| Load balancer | Requests that reached the edge, backend failures | DNS and network failures before it |
| Server | Detailed errors | Requests that never arrived, crashes before logging |

## Common SLI mistakes
- Averaging latency instead of counting requests under a threshold
- Averaging percentiles across hosts, which is not mathematically valid
- Counting health checks as user traffic
- Treating HTTP 200 as success when the body reports an error
- Excluding all 4xx, which hides a release that breaks authentication
