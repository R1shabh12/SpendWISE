"""Detect monthly payment candidates by merchant."""

from collections import defaultdict
from datetime import date
from decimal import Decimal
from statistics import median


def recurring(
    rows,
    *,
    min_gap=25,
    max_gap=35,
    tolerance=Decimal("0.10"),
    min_payments=3,
):
    groups = defaultdict(list)
    for row in rows:
        amount = Decimal(row["amount"])
        if amount > 0:
            merchant = row["merchant"].strip().casefold()
            groups[merchant].append((date.fromisoformat(row["date"]), amount))

    candidates = []
    for merchant, payments in groups.items():
        payments.sort()
        best_start = best_end = run_start = 0
        for index in range(1, len(payments)):
            day, amount = payments[index]
            previous_day, previous_amount = payments[index - 1]
            gap = (day - previous_day).days
            if not min_gap <= gap <= max_gap or abs(amount - previous_amount) > previous_amount * tolerance:
                run_start = index

            # Keep the latest run when two runs have the same length.
            if index - run_start >= best_end - best_start:
                best_start, best_end = run_start, index

        count = best_end - best_start + 1
        if count >= min_payments:
            monthly_amount = median(amount for _, amount in payments[best_start : best_end + 1])
            candidates.append((merchant, monthly_amount, count))

    return sorted(candidates, key=lambda candidate: candidate[1], reverse=True)
