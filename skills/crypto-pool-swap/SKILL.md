---
name: crypto-pool-swap
description: "Simulate an exact-input swap against a constant-product pool. Use to distinguish fee drag, curve impact and the new pool price."
---

# Constant-Product Swap Analysis

## Prepare the inputs

Enter the two positive pool balances as reserve_in and reserve_out, a positive amount_in and the input fee in fee_bps. Use whole-token equivalents for both reserves and the trade.

Required fields are `reserve_in`, `reserve_out`, `amount_in`, `fee_bps`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Subtract the fee from input for pricing, then multiply reserve_out by net input divided by reserve_in plus net input. Add the full input to the pool and remove the output. Compare effective rates with the initial reserve ratio.

## Interpret the result

Quote output per input, both reserves after the hypothetical swap, the fee in input tokens, curve discount on net input and all-in discount on gross input. The two discounts overlap.

This continuous model retains fees in the pool. It omits atomic-unit rounding, transfer taxes, gas, competing trades and concentrated liquidity.

If validation fails, surface the specific issue. Never replace missing observations with example values.
