---
name: performance-attribution
description: "Explain a portfolio's one-period excess return by sector allocation, selection and interaction versus its benchmark."
---

# Brinson performance attribution

## Prepare the inputs

Use beginning weights and single-period sector returns for the portfolio and benchmark in exactly the same sector order. Each long-only weight vector must sum to one.

Required fields are `weights`, `benchmark_weights`, `returns`, `benchmark_returns`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Use Brinson–Fachler allocation relative to the total benchmark return. Selection uses benchmark sector weights and the interaction term uses active weights.

## Interpret the result

Show all three contributions and their sum against actual excess return. Identify positive and negative sector drivers by original index.

A sector absent from one side still needs an explicit return convention. Multi-period effects require linking.

If validation fails, surface the specific issue. Never replace missing observations with example values.
