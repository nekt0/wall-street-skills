---
name: bootstrap-mean
description: "Estimate a percentile confidence interval for the mean of a return or signal series with reproducible circular block resampling."
---

# Block bootstrap for the mean

## Prepare the inputs

Supply chronological `values`, at least three, a `block` length from 1 to n − 1, 100–100000 `draws`, a two-sided `confidence` between 0 and 1 exclusive, and a nonnegative integer `seed`.

Required fields are `values`, `block`, `draws`, `confidence`, `seed`. Use [the sample](examples/input.json) for shape only. Resolve material gaps with the user and identify any assumptions. Keep observations and scenarios separate.

## Run the calculation

Use Python 3.10 or newer. Resolve [the script](scripts/run.py) relative to this skill directory. Pass a local JSON file, or use `-` to supply the object on stdin. Do not send financial data to external services.

```sh
python scripts/run.py input.json
```

Draw starting indices with replacement and copy contiguous blocks, wrapping at the end. Truncate each resample to n values. Use linearly interpolated percentiles of simulated means for a central interval.

## Interpret the result

Give the original mean, interval, bootstrap standard error, seed and block size. A block of one resamples individual observations. Test sensitivity to a longer block for dependent data.

Circular resampling assumes a stable distribution over the window. It cannot reproduce breaks or extremes missing from that sample.

If validation fails, surface the specific issue. Never replace missing observations with example values.
