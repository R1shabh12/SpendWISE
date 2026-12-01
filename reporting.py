"""Present and export recurring payment estimates."""

import csv


def print_report(candidates):
    print("Possible monthly subscriptions")
    for merchant, amount, count in candidates:
        print(f"{merchant:20} Rs {amount:.2f} ({count} payments)")
    total = sum(amount for _, amount, _ in candidates)
    print(f"Estimated monthly total: Rs {total:.2f}")


def write_report(path, candidates):
    with path.open("x", encoding="utf-8", newline="") as destination:
        writer = csv.writer(destination)
        writer.writerow(("merchant", "estimated_monthly_inr", "payment_count"))
        for merchant, amount, count in candidates:
            # Prevent spreadsheet programs from interpreting merchant text as a formula.
            if merchant.startswith(("=", "+", "-", "@")):
                merchant = "'" + merchant
            writer.writerow((merchant, f"{amount:.2f}", count))
