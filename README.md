# SpendWise

A small CSV analysis tool for spotting recurring payments and estimating monthly subscription costs.

## Getting started

```bash
python main.py sample.csv
```

## Notes

Input columns: date, merchant, amount. The sample is made-up transaction data in INR. A recurring candidate has at least three payments with 25–35 day gaps and similar amounts (within 10%). It can flag ordinary repeat purchases too.

## Tests

```bash
python -m unittest discover -s tests
```
