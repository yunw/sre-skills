# Translate the question, not the query syntax

Example: did a client deadline expire after a write committed?

| Evidence needed | Possible sources | Check before interpreting |
|---|---|---|
| Client timeouts / eligible operations by version | Prometheus counters, CloudWatch metrics, Datadog metrics | Use interval deltas for counters; aggregate counts before dividing. |
| Attempts around the deadline | Splunk events, Loki logs, exported JSON | Compare event time, not index time. Deduplicate repeated log ingestion. |
| Critical path across services | OpenTelemetry spans in any trace backend, APM exports | Check parentage, retries, sampling policy and clock skew. A missing span is not a missing call. |
| Durable effects per operation | Read-only ledger export or reconciliation report | Count distinct committed effects, not success log lines. Include late writes. |

On any other stack, request equivalent fields: event time with offset, environment, build, operation key, attempt ID, outcome and effect ID. A spreadsheet is sufficient. If keys are absent, request redacted stable aliases, not raw user data.
