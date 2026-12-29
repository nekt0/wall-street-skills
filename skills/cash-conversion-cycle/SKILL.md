---
name: cash-conversion-cycle
description: "Break a working capital cycle into customer collection, inventory and supplier payment days. Estimate the cash impact of one fewer collection day."
---

# Cash Conversion Cycle

## Prepare the inputs

Use actual period days and positive flows of credit_sales, cost of goods sold (cogs) and credit_purchases. Enter two nonnegative balances per category, opening then closing. Keep monetary units consistent.

Required fields are `days`, `credit_sales`, `cogs`, `credit_purchases`, `receivables`, `inventory`, `payables`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Multiply each average balance by days and divide by its corresponding flow. The cycle equals collection days plus inventory days less payable days. Credit sales per day approximates cash tied up in a day of collections.

## Interpret the result

Show all three components. Separate customer collections from longer supplier terms when explaining the cycle. Check whether the balances reflect a typical month.

Cash sales, nontrade payables or purchases estimated from cost of sales can distort this comparison. A negative cycle can occur in normal operations.

If validation fails, surface the specific issue. Never replace missing observations with example values.
