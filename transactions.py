"""Read and validate transaction CSV files."""

import csv
from datetime import date
from decimal import Decimal, InvalidOperation


def read_transactions(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source, strict=True)
        required = {"date", "merchant", "amount"}
        missing = required.difference(reader.fieldnames or ())
        if missing:
            raise ValueError(f"Missing CSV columns: {', '.join(sorted(missing))}")

        for row in reader:
            line = reader.line_num
            if None in row or any(row[column] is None for column in required):
                raise ValueError(f"CSV line {line}: wrong number of fields")
            try:
                amount = Decimal(row["amount"])
                if not amount.is_finite():
                    raise InvalidOperation
            except InvalidOperation:
                raise ValueError(f"CSV line {line}: amount must be a finite number") from None
            if amount <= 0:
                continue
            if not row["merchant"].strip():
                raise ValueError(f"CSV line {line}: merchant is empty")
            try:
                date.fromisoformat(row["date"])
            except ValueError:
                raise ValueError(f"CSV line {line}: date must be a valid ISO date") from None
            yield row
