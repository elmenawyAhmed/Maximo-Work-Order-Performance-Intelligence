"""Synthetic work order walkthrough. Run with Python 3.8+."""
from collections import Counter
from itertools import groupby

# Each pair gives the status and elapsed hours in that status.
orders = {
    "A": [("WAPPR", 12), ("APPR", 3), ("INPRG", 2), ("COMP", 1)],
    "B": [("WAPPR", 6), ("HOLD", 2), ("INPRG", 1), ("HOLD", 3), ("INPRG", 2)],
}
hours = Counter()
for order, events in orders.items():
    path = [status for status, _ in groupby(s for s, _ in events)]
    for status, duration in events:
        hours[status] += duration
    print(order, "changes", len(path) - 1, "repeated hold", path.count("HOLD") >= 2)

for status, duration in hours.most_common():
    print(status, duration, "hours", f"{duration / sum(hours.values()):.1%}")

# Days from previous finish to next report for already matched eligible repairs.
def repeat_rate(gaps, window=30):
    if not gaps:
        return None
    return sum(g is not None and 0 <= g <= window for g in gaps) / len(gaps)

assert repeat_rate([]) is None
assert repeat_rate([None, 12, 30, 31]) == 0.5
print("Separate repair example", f"{repeat_rate([None, 12, 30, 31]):.0%}")
