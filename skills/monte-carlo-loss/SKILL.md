---
name: monte-carlo-loss
description: "Simulate terminal portfolio losses under a seeded lognormal model and compare simulated loss probability and expected wealth with analytical benchmarks."
---

# Simulated terminal loss

## Prepare the inputs

Provide positive `capital`, `annual_log_mean` as the mean annual log return, positive `annual_vol` as annual log-return standard deviation, positive `years`, an even count of 100–100000 `paths`, and a nonnegative integer `seed`.

Required fields are `capital`, `annual_log_mean`, `annual_vol`, `years`, `paths`, `seed`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Generate antithetic standard normal pairs from a local seeded generator. Compound exponential terminal log returns, sort monetary losses and use the nearest-rank 95th percentile and worst 5% mean, including fractional boundary weight.

## Interpret the result

Compare realized simulated loss frequency and average terminal wealth with their theoretical counterparts. State the seed and horizon. At zero log drift, paired shocks force the loss frequency to one half.

The simulation models only terminal wealth under fixed parameters. It cannot measure path-dependent drawdown or intra-horizon liquidation risk, and antithetic pairs are dependent.

If validation fails, surface the specific issue. Never replace missing observations with example values.
