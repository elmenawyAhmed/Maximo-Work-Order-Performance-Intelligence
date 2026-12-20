# Which delay should a maintenance manager investigate first?

A work order marked INPRG can look healthy even after several interruptions. A supervisor needs the status history to see those interruptions and the maintenance notes to understand them.

## Demonstration report

The source report was built with IBM Maximo, Eclipse BIRT, DB2 SQL and JavaScript. All figures below come from intentionally unreliable demonstration data. They illustrate how to read the report and cannot establish actual performance.

| Stage | Orders entering stage | Share of tracked hours |
|---|---:|---:|
| Approval | 69 | 60.29% |
| Awaiting start | 16 | 19.90% |
| Other statuses | 8 | 6.78% |
| Execution | 14 | 5.49% |
| On hold | 14 | 4.96% |
| Closing | 1 | 2.59% |
| Waiting for materials | 0 | 0.00% |

Rounding affects the total. Orders can enter multiple stages. Approval and waiting to start together account for **79.19%** of recorded hours. Before changing staffing, check whether NEW includes incomplete requests and whether approved jobs had crews and parts available.

## Supervisor walkthrough

Four of 69 orders were flagged. One recorded nine changes against a threshold of eight. Three entered hold twice. One followed this path:

```text
NEW → HOLD → INPRG → HOLD → INPRG
```

Compare the two hold notes with parts issue dates and crew assignments. If both pauses followed a missing part, test a parts readiness check before dispatch. Assign a planner and review repeat holds weekly.

Only one closed order had a measurable cycle. No repairs met the eligibility criteria. The report cannot support a conclusion about typical completion times or repair quality.

## Pilot and decision

1. **Days 1–30.** Validate site-specific status mappings, asset identifiers and repair dates. Collect a baseline and enough prior history for the rework window.
2. **Days 31–60.** Test one intervention at one site. Record the owner, due date, evidence and outcome for each flagged order.
3. **Days 61–90.** Compare similar work types and priorities over equal periods. Track median approval hours, repeated-hold share and supervisor preparation time. Check repair quality before expanding.

Expected benefits include faster triage and fewer avoidable interruptions. Measure them during the pilot. Financial savings require independently validated labor or downtime costs.
