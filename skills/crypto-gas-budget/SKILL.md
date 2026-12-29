---
name: crypto-gas-budget
description: "Audit a standard Ethereum execution fee under a base fee, capped priority fee and gas limit. Use to reconcile actual gas cost with a maximum budget in ETH and fiat."
---

# Ethereum Execution Fee Budget

## Prepare the inputs

Enter positive integer gas_limit and charged gas_used, block base_gwei, tip_cap_gwei and max_gwei per unit of gas, and a positive eth_price in reporting currency per ETH.

Required fields are `gas_limit`, `gas_used`, `base_gwei`, `tip_cap_gwei`, `max_gwei`, `eth_price`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Cap the effective tip at the lesser of the priority cap and maximum fee minus base fee. Multiply charged gas by effective gwei and divide by one billion for ETH. Calculate maximum budget using the full gas limit and fee cap.

## Interpret the result

Reconcile burn and tip to total fee. Compare actual cost with the maximum in both currencies. If base fee exceeds the cap, report the inclusion constraint rather than charging a fictional fee.

This is a standard execution-gas calculation. Exclude blob fees, rollup data fees and transferred asset value. Unspent budget is not an additional cash inflow.

If validation fails, surface the specific issue. Never replace missing observations with example values.
