---
name: trading-comparables
description: "Build a peer EV to EBITDA valuation range with transparent exclusions. Use for a relative valuation from aligned peer and target operating earnings."
---

# Peer Multiple Valuation

## Prepare the inputs

Align peer_ev and peer_ebitda by company. Use consistent definitions and the same trailing or forecast horizon. Supply positive target_ebitda, signed net_debt and positive diluted shares. Each company's EV and EBITDA must use matching units.

Required fields are `peer_ev`, `peer_ebitda`, `target_ebitda`, `net_debt`, `shares`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Exclude peers with nonpositive EV or EBITDA and require at least three usable peers. Use inclusive linearly interpolated 25th, 50th and 75th percentiles of the remaining multiples. Apply each to target EBITDA then subtract net debt.

## Interpret the result

Return lower quartile, median and upper quartile values in that order. Map one-based exclusions back to the companies. Discuss comparability of margins, growth and lease accounting.

The range depends on peer selection and gives equal weight to each peer. A negative residual signals EV below net debt, not a tradable negative share price.

If validation fails, surface the specific issue. Never replace missing observations with example values.
