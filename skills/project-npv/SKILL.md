---
name: project-npv
description: "Discount a conventional investment project and solve for its internal rate of return and discounted payback. Use for a single initial outlay followed by annual inflows."
---

# Project NPV and Payback

## Prepare the inputs

Enter a positive initial_cost at time zero, annual_inflows in end-of-year order, and an annual discount_rate above minus one in decimal form. Use net cash inflows after taxes and investment. Include any resale proceeds in the final year.

Required fields are `initial_cost`, `annual_inflows`, `discount_rate`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Discount each cash flow at the stated rate. Interpolate discounted payback within the first year cumulative discounted inflows cover the cost. Solve the unique IRR by bracketing and bisection in annual discount-factor space.

## Interpret the result

Give NPV in currency, profitability index and decimal IRR. Compare the sign of NPV with the gap between IRR and the hurdle rate. Null payback means the discounted initial cost was not recovered.

Needs nonnegative subsequent inflows and at least one positive inflow. Interpolated payback assumes cash accrues evenly within the crossing year. Irregular dates require date-specific discounting.

If validation fails, surface the specific issue. Never replace missing observations with example values.
