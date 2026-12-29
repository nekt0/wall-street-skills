---
name: crypto-token-unlocks
description: "Build a monthly token unlock calendar with multiple vesting cliffs and tranche lengths. Use to monitor changes in modeled float and identify the largest unlock."
---

# Token Unlock Calendar

## Prepare the inputs

Use positive starting_float before month one. For each separate allocation supply a positive token amount, first_months as one-based first release months, and tranches as a positive integer count of equal monthly releases. Set months from 1 to 1200.

Required fields are `starting_float`, `allocations`, `first_months`, `tranches`, `months`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Each allocation releases one equal tranche per month starting at its first release month. Sum simultaneous releases, add them to float and measure each release against the prior month's float.

## Interpret the result

List monthly increases and dilution relative to starting float. Highlight the earliest largest token release, terminal modeled float and amounts scheduled beyond the window.

No catch-up accrues during the cliff. Unlocked tokens enter modeled float immediately, which can differ from circulating supply or exchange sales.

If validation fails, surface the specific issue. Never replace missing observations with example values.
