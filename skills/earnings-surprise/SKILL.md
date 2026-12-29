---
name: earnings-surprise
description: "Compare reported versus consensus revenue and EPS, including negative EPS estimates, and describe a mixed earnings release."
---

# Earnings surprise decomposition

## Prepare the inputs

Use actual revenue and positive revenue_estimate in comparable units. Give eps and eps_estimate for the same quarter and accounting basis. Record the consensus timestamp before the announcement.

Required fields are `revenue`, `revenue_estimate`, `eps`, `eps_estimate`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Compute actual less estimate for each metric. Divide the EPS difference by absolute estimated EPS so a narrower expected loss reads as positive. A zero EPS estimate has no percentage surprise.

## Interpret the result

Give revenue and EPS differences, sign and percentage surprise where defined. Mention any difference in GAAP versus adjusted basis. Preserve the estimate source.

An earnings beat does not establish why the stock moved. A near-zero estimate can make percentage changes misleading.

If validation fails, surface the specific issue. Never replace missing observations with example values.
