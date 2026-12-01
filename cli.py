"""Command-line interface for SpendWise."""

import argparse
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path

from .detection import recurring
from .reporting import print_report, write_report
from .transactions import read_transactions


def percentage(argument):
    try:
        value = Decimal(argument)
    except InvalidOperation:
        raise argparse.ArgumentTypeError("enter a percentage from 0 to 100") from None
    if not value.is_finite() or not 0 <= value <= 100:
        raise argparse.ArgumentTypeError("enter a percentage from 0 to 100")
    return value


def main(argv=None):
    parser = argparse.ArgumentParser(description="Spot possible monthly subscriptions in a transaction CSV.")
    parser.add_argument("csv", nargs="?", type=Path, default=Path("sample.csv"))
    parser.add_argument("--min-gap", type=int, default=25, help="minimum days between payments (default: 25)")
    parser.add_argument("--max-gap", type=int, default=35, help="maximum days between payments (default: 35)")
    parser.add_argument("--tolerance-percent", type=percentage, default=Decimal("10"),
                        help="maximum change between payment amounts (default: 10)")
    parser.add_argument("--min-payments", type=int, default=3, help="minimum consecutive payments (default: 3)")
    parser.add_argument("--output", type=Path, metavar="CSV", help="save results to a new CSV file")
    args = parser.parse_args(argv)
    if not 1 <= args.min_gap <= args.max_gap:
        parser.error("expected 1 <= --min-gap <= --max-gap")
    if args.min_payments < 2:
        parser.error("--min-payments must be at least 2")

    try:
        candidates = recurring(
            read_transactions(args.csv),
            min_gap=args.min_gap,
            max_gap=args.max_gap,
            tolerance=args.tolerance_percent / 100,
            min_payments=args.min_payments,
        )
        if args.output is not None:
            write_report(args.output, candidates)
    except (OSError, ValueError, csv.Error, ArithmeticError) as error:
        parser.exit(1, f"SpendWise: {error}\n")

    print_report(candidates)
    return 0
