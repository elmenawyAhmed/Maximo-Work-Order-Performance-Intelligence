# Metric definitions

Use site and order number together. Sort status events by timestamp and event ID. Merge consecutive identical statuses before counting changes.

| Metric | Calculation and interpretation |
|---|---|
| Closed cycle | Report to closure for closed orders with valid history. Show open age separately. |
| Stage hours | Sum all visits per order. End a current visit at report run time. Elapsed hours may overlap across orders. |
| Stage mean | Divide stage hours by orders entering that stage. |
| Stage share | Divide stage hours by all tracked stage hours. Rank by cumulative hours. |
| Workflow review | Flag at eight or more changes or two or more hold entries in the demonstration. |
| Repeat repair | Match the most recent previous completed repair on the same site and asset. The new report must fall within 30 days after that finish, including the boundary. |
| Rework rate | Divide flagged repeat repairs by all eligible completed CM or EM repairs with asset and valid dates. Display N/A when there are none. |
| Average gap | Mean elapsed days among qualifying repeats only. |
| Frequent code | Count recorded problem codes among repeats, falling back to failure class. Review the underlying repair before assigning cause. |

The reporting period selects orders by report date. Include prior repair history before the selected start. Validate local synonyms before comparing sites. A repeat is a review signal, not proof of a failed repair.
