---
name: portfolio-concentration
description: "Audit concentration across nonnegative holding values. Compute top exposures, Herfindahl concentration and the effective number of holdings."
---

# Portfolio concentration

## Prepare the inputs

Aggregate duplicate issuers first. Send values in one currency and top_n between one and the number of holdings. Include cash only if it should count as a separate exposure.

Required fields are `values`, `top_n`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Normalize position values by total value. Sum squared weights on a zero-to-one scale, invert the result and rank the largest exposures.

## Interpret the result

Return top positions in original zero-based order indices and their combined weight. Contrast the effective holding count with the number of positive positions.

This measure ignores correlation, common underlying holdings, derivatives and sector dependence.

If validation fails, surface the specific issue. Never replace missing observations with example values.
