---
name: ipo-proceeds
description: "Separate cash raised by the issuer from shares sold by existing owners in an offering. Use to estimate net proceeds, ownership dilution and post-offer equity capitalization."
---

# IPO Proceeds and Dilution

## Prepare the inputs

Use existing_shares before the deal, primary new_shares and secondary_shares sold by existing holders. Enter offer_price per share, a decimal underwriting_rate on both tranches, and separate issuer_costs in the money scale implied by price times shares.

Required fields are `existing_shares`, `new_shares`, `secondary_shares`, `offer_price`, `underwriting_rate`, `issuer_costs`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Apply the underwriting discount separately to primary and secondary proceeds. Subtract other issuer expenses only from primary proceeds. Add primary issuance alone to the post-offer share count.

## Interpret the result

Distinguish the headline deal size from cash received by the issuer. Show offer shares as a fraction of post-offer shares and the ownership dilution from new issuance alone.

Assumes one share class, fixed offer price and no overallotment, exercise of options or seller taxes. Ownership dilution differs from book-value dilution.

If validation fails, surface the specific issue. Never replace missing observations with example values.
