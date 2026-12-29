# Worked examples

[Back to Wall Street Skills](../README.md) · [All 100 skills](../CATALOG.md) · [Agent prompts](../docs/prompts.md)

## Six checks on Apple’s FY2024 Form 10-K

[Run the six-job input](apple-fy2024.json) using the CLI from the repository root.

```sh
python wss.py batch examples/apple-fy2024.json
```

Source figures come from [Apple's fiscal 2024 Form 10-K, Item 8](https://www.sec.gov/Archives/edgar/data/320193/000032019324000123/aapl-20240928.htm). Compare the fiscal years ended September 30, 2023 and September 28, 2024. The company's fiscal 2023 contained 53 weeks and 2024 contained 52. These are reported changes without a week-count adjustment.

Use USD millions throughout. Convert reported weighted-average basic shares from thousands into millions. For the first job the ordered categories are Products and Services, which are revenue categories rather than geographical operating segments.

| Check | What should reconcile |
| --- | --- |
| Revenue attribution | Product revenue fell 3,219 and Services grew 10,969. The sum is the 7,750 increase in consolidated sales. |
| Operating profit | Operating profit rose from 114,301 to 123,216. The sales effect, gross margin effect and expense effect sum to 8,915. |
| Basic EPS | Net income declined. Fewer weighted-average shares offset about $0.155 of the roughly $0.207 per-share earnings decline. Rounded basic EPS moved from $6.16 to $6.11. |
| DuPont | Average equity was 59,548. Net income of 93,736 divided by that base gives about 157.41% ROE. The average asset-to-equity multiplier was about 6.03. |
| Balance sheet | Assets of 364,980 equal liabilities of 308,030 plus equity of 56,950. Working capital was −23,405. |
| Cash movement | Starting cash including restricted cash of 30,737 plus operating cash flow of 118,254, investing cash flow of 2,935 and financing cash flow of −121,983 equals 29,943. |

Quick assets use a conservative selection of cash, current marketable securities and trade receivables, excluding vendor non-trade receivables. Those three balances total 98,581. The cash movement uses the statement of cash flows and assumes no additional unlisted FX or other line. Both reconciliation tolerances are 0.5 million. No investment recommendation is implied.

### Make a batch

Use a JSON array of objects with exactly two keys, `skill` and `input`. The input field contains that calculator’s JSON object. Preserve matching dates, units and security order across related jobs. The CLI returns the results in input order. An invalid job stops the batch and identifies the affected job before any results are printed.

## Price history

[prices.csv](prices.csv) contains 12 daily price inputs. Run four calculations with a three-bar window and a 10 basis point fee per side.

```sh
python wss.py prices examples/prices.csv --window 3 --periods-per-year 252 --fee-bps 10
```

- The underlying falls from 111 to 99 before recovering. Close-to-close maximum drawdown is 10.81%.
- The rolling volatility calculation uses the sample standard deviation of the last three simple returns, annualized by the square root of 252.
- Overnight and intraday growth factors multiply to 1.16 over the full close-to-close history.
- The trend test scores nine bars after warm-up, makes two round trips and earns about 7.39% gross or 6.96% after four fills. Buy and hold across the same nine bars earns about 9.22% after costs.

The full-history statistics describe the underlying. The strategy starts later and has its own benchmark. Match the number of observations per year to your series. No rows are invented for gaps, weekends or halts. The backtest assumes exact fills with no spread or slippage.

## Change a valuation

Start from [the DCF input contract](../skills/dcf-valuation/SKILL.md). For a five-year forecast, save the following as `my-case.json` in the repository root. Use consistent scales, such as millions of dollars and millions of shares.

```json
{
  "fcff": [40, 44, 49, 52, 54],
  "wacc": 0.095,
  "terminal_growth": 0.03,
  "net_debt": 80,
  "shares": 25
}
```

```sh
python wss.py run dcf-valuation my-case.json
```

With the inputs above, 9.5% WACC gives **25.78** per share. Increasing WACC to 10.5% yields **21.85**.

## One skill at a time

Use `python wss.py show NAME` to inspect requirements and `python wss.py run NAME skills/NAME/examples/input.json` to run its input file. Change the relevant JSON values in a separate file before running `python wss.py run NAME my-case.json`. Rates and simple returns use decimal fractions unless a field explicitly says otherwise. One basis point is 0.0001.
