---
name: liquidity-horizon
description: "Estimate how many sessions a hypothetical sale needs under a volume participation cap and a stressed volume haircut."
---

# Liquidation timeline

## Prepare the inputs

Use positive position units and recent full-session traded volumes in matching units. Set participation in (0, 1], haircut in [0, 1), and deadline as a positive number of sessions.

Required fields are `units`, `volumes`, `participation`, `haircut`, `deadline`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Apply the participation limit to median observed daily volume. Reduce that capacity by the volume haircut and round the required sessions up.

## Interpret the result

Compare normal and stressed sessions, daily capacity and the inventory remaining by the deadline. Explain a zero median volume as an unavailable estimate.

Volume is a liquidity proxy. The schedule assumes fractional units and ignores price impact, halts and competition for fills.

If validation fails, surface the specific issue. Never replace missing observations with example values.
