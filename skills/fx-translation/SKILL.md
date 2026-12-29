---
name: fx-translation
description: "Separate an unhedged foreign asset's home-currency return into local asset performance, FX movement and the interaction term."
---

# Foreign currency return bridge

## Prepare the inputs

Supply local start and end values of the same position with no external flows. Quote FX at both endpoints as units of home currency per unit of foreign currency.

Required fields are `local_start`, `local_end`, `fx_start`, `fx_end`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Convert the two endpoints and compare their ratio with the product of local and currency gross returns. Interaction is the product of the two simple returns.

## Interpret the result

Identify the quote direction, home currency gain and return, plus local, FX and interaction contributions. Reverse a reciprocal quote before running.

The bridge assumes an unhedged investment without intermediate flows. Use reinvested local values when measuring total return.

If validation fails, surface the specific issue. Never replace missing observations with example values.
