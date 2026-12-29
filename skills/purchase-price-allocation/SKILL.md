---
name: purchase-price-allocation
description: "Build a simplified full acquisition bridge from identifiable net book assets to fair value and residual goodwill. Use to test the effect of taxable asset step-ups on the opening balance sheet."
---

# Purchase Price Allocation

## Prepare the inputs

Assume purchase of 100% with no previous ownership. Pass fair consideration, identifiable net_book_assets excluding old goodwill, nonnegative tangible_step_up and new_intangibles, signed other_net_adjustment already net of taxes, and decimal tax_rate.

Required fields are `consideration`, `net_book_assets`, `tangible_step_up`, `new_intangibles`, `other_net_adjustment`, `tax_rate`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Assume the two identified step-ups do not increase the tax basis. Deduct the resulting deferred tax liability from adjusted identifiable net assets. Split the residual into positive goodwill or a potential bargain excess.

## Interpret the result

Tie the consideration to net identifiable assets plus goodwill less any potential bargain excess. Show deferred tax separately. A bargain excess requires rechecking assumptions before any accounting conclusion.

A teaching model for one simple transaction. It omits contingent tax exceptions, prior holdings, minority interests and subsequent measurement. Verify fair values and tax treatment with the transaction documentation.

If validation fails, surface the specific issue. Never replace missing observations with example values.
