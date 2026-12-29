[← Wall Street Skills](README.md) · [Agent prompts](docs/prompts.md) · [Methods and sources](SOURCES.md)

# All 100 skills

Pick a question. Open the skill name for its method and assumptions, or **JSON** for the input file.

| Section | Try a prompt |
| :--- | :--- |
| [Quant Research](#quant-research) (20) | [Which signals arrived too late?](docs/prompts.md#quant-research) |
| [Trading](#trading) (15) | [Which exit fired first?](docs/prompts.md#trading) |
| [Financial Analysis](#financial-analysis) (15) | [What drove EPS growth?](docs/prompts.md#financial-analysis) |
| [Investment Banking](#investment-banking) (10) | [When does the deal dilute EPS?](docs/prompts.md#investment-banking) |
| [Risk Management](#risk-management) (10) | [How do I average 1½ losses?](docs/prompts.md#risk-management) |
| [Portfolio Management](#portfolio-management) (10) | [Where did the excess return come from?](docs/prompts.md#portfolio-management) |
| [Crypto Research](#crypto-research) (10) | [Who paid funding at each settlement?](docs/prompts.md#crypto-research) |
| [Market Intelligence](#market-intelligence) (10) | [Which filing could I have used?](docs/prompts.md#market-intelligence) |

**Run a skill** from the repository root with Python 3.10+. To switch skills, replace both occurrences of `book-sweep` with the ID under a skill name. You can also supply a path to your own JSON.

```sh
python wss.py run book-sweep skills/book-sweep/examples/input.json
```

Search by keyword with `python wss.py list volatility` or inspect the inputs with `python wss.py show book-sweep`.

## Quant Research

[↑ Index](#all-100-skills) · [Copy a prompt](docs/prompts.md#quant-research) · `python wss.py list --category quant`

| Skill | Question & input |
| :--- | :--- |
| [Block bootstrap for the mean](skills/bootstrap-mean/SKILL.md)<br>`bootstrap-mean` | How wide is the bootstrap interval for the mean return? · [JSON](skills/bootstrap-mean/examples/input.json) |
| [Market-adjusted event study](skills/event-study/SKILL.md)<br>`event-study` | How did the stock perform relative to the market around an event? · [JSON](skills/event-study/examples/input.json) |
| [Sector-neutral signals](skills/factor-neutralization/SKILL.md)<br>`factor-neutralization` | Which signals survive after I remove sector averages? · [JSON](skills/factor-neutralization/examples/input.json) |
| [Single-factor attribution](skills/factor-regression/SKILL.md)<br>`factor-regression` | How much variation does one factor explain? · [JSON](skills/factor-regression/examples/input.json) |
| [Newey–West mean uncertainty](skills/hac-mean/SKILL.md)<br>`hac-mean` | How does serial dependence change the mean’s standard error? · [JSON](skills/hac-mean/examples/input.json) |
| [Drawdown and recovery](skills/max-drawdown/SKILL.md)<br>`max-drawdown` | How deep was the worst decline, and when did it recover? · [JSON](skills/max-drawdown/examples/input.json) |
| [Next-open trend backtest](skills/moving-average-backtest/SKILL.md)<br>`moving-average-backtest` | Did a next-open trend rule beat buy and hold after fees? · [JSON](skills/moving-average-backtest/examples/input.json) |
| [False discovery control](skills/multiple-testing/SKILL.md)<br>`multiple-testing` | Which results survive a false discovery rate adjustment? · [JSON](skills/multiple-testing/examples/input.json) |
| [Pairs spread calibration](skills/pairs-hedge/SKILL.md)<br>`pairs-hedge` | How far is the latest spread from its calibration mean? · [JSON](skills/pairs-hedge/examples/input.json) |
| [Point-in-time data alignment](skills/point-in-time-join/SKILL.md)<br>`point-in-time-join` | Which releases were usable at each decision time? · [JSON](skills/point-in-time-join/examples/input.json) |
| [Cross-sectional tail spread](skills/quantile-spread/SKILL.md)<br>`quantile-spread` | What was the return gap between high and low scores? · [JSON](skills/quantile-spread/examples/input.json) |
| [Rank information coefficient](skills/rank-ic/SKILL.md)<br>`rank-ic` | Did higher scores predict higher return ranks? · [JSON](skills/rank-ic/examples/input.json) |
| [Market regime transitions](skills/regime-transitions/SKILL.md)<br>`regime-transitions` | How often did the market stay in the same state? · [JSON](skills/regime-transitions/examples/input.json) |
| [Lagged return dependence](skills/return-autocorrelation/SKILL.md)<br>`return-autocorrelation` | Which lag had the strongest absolute correlation? · [JSON](skills/return-autocorrelation/examples/input.json) |
| [Mean-reversion half-life](skills/reversion-half-life/SKILL.md)<br>`reversion-half-life` | How long does the model take to halve a shock? · [JSON](skills/reversion-half-life/examples/input.json) |
| [Rolling realized volatility](skills/rolling-volatility/SKILL.md)<br>`rolling-volatility` | Where does current volatility rank in its own history? · [JSON](skills/rolling-volatility/examples/input.json) |
| [Out-of-sample z-score](skills/rolling-zscore/SKILL.md)<br>`rolling-zscore` | Which values look unusual using only earlier observations? · [JSON](skills/rolling-zscore/examples/input.json) |
| [Momentum with a skip period](skills/skip-momentum/SKILL.md)<br>`skip-momentum` | How much of the price move came before the skipped period? · [JSON](skills/skip-momentum/examples/input.json) |
| [Volatility targeting replay](skills/volatility-target/SKILL.md)<br>`volatility-target` | How often did the exposure cap bind in the replay? · [JSON](skills/volatility-target/examples/input.json) |
| [Walk-forward validation folds](skills/walk-forward-split/SKILL.md)<br>`walk-forward-split` | Where should each training window end to leave a fixed gap? · [JSON](skills/walk-forward-split/examples/input.json) |

## Trading

[↑ Index](#all-100-skills) · [Copy a prompt](docs/prompts.md#trading) · `python wss.py list --category trading`

| Skill | Question & input |
| :--- | :--- |
| [Call Auction Clearing Price](skills/auction-cross/SKILL.md)<br>`auction-cross` | Which price matches the most volume in a call auction? · [JSON](skills/auction-cross/examples/input.json) |
| [Order Book Sweep](skills/book-sweep/SKILL.md)<br>`book-sweep` | How much of the order fills before the price limit? · [JSON](skills/book-sweep/examples/input.json) |
| [Stop and Target Replay](skills/bracket-replay/SKILL.md)<br>`bracket-replay` | What are the possible exits when one bar hits both levels? · [JSON](skills/bracket-replay/examples/input.json) |
| [Breakout Follow-Through](skills/breakout-audit/SKILL.md)<br>`breakout-audit` | How often did the price keep moving after a channel break? · [JSON](skills/breakout-audit/examples/input.json) |
| [Order Book Depth Imbalance](skills/depth-imbalance/SKILL.md)<br>`depth-imbalance` | Does the top quote hide an imbalance deeper in the book? · [JSON](skills/depth-imbalance/examples/input.json) |
| [Execution vs Market VWAP](skills/execution-vwap/SKILL.md)<br>`execution-vwap` | What did the fills cost versus market VWAP, including fees? · [JSON](skills/execution-vwap/examples/input.json) |
| [Fill Reconciliation](skills/fill-reconciliation/SKILL.md)<br>`fill-reconciliation` | Which broker fills are missing or different in my ledger? · [JSON](skills/fill-reconciliation/examples/input.json) |
| [Implementation Shortfall](skills/implementation-shortfall/SKILL.md)<br>`implementation-shortfall` | How much did delay, execution, missed fills and fees cost? · [JSON](skills/implementation-shortfall/examples/input.json) |
| [Paper Trading Ledger](skills/paper-ledger/SKILL.md)<br>`paper-ledger` | How much gain is realized and how much remains in inventory? · [JSON](skills/paper-ledger/examples/input.json) |
| [Round-Trip Break-Even Price](skills/round-trip-costs/SKILL.md)<br>`round-trip-costs` | What exit price covers both commissions and ticket charges? · [JSON](skills/round-trip-costs/examples/input.json) |
| [Overnight vs Intraday Attribution](skills/session-attribution/SKILL.md)<br>`session-attribution` | How much return came overnight versus during the session? · [JSON](skills/session-attribution/examples/input.json) |
| [Quoted and Effective Spread Audit](skills/spread-audit/SKILL.md)<br>`spread-audit` | How did the effective spread compare with the quoted spread? · [JSON](skills/spread-audit/examples/input.json) |
| [Trade Log Expectancy](skills/trade-expectancy/SKILL.md)<br>`trade-expectancy` | What was the average net result per unit of initial risk? · [JSON](skills/trade-expectancy/examples/input.json) |
| [Volume-Weighted Lot Schedule](skills/volume-schedule/SKILL.md)<br>`volume-schedule` | How do whole lots fit the forecast volume in each interval? · [JSON](skills/volume-schedule/examples/input.json) |
| [Wilder Average True Range](skills/wilder-atr/SKILL.md)<br>`wilder-atr` | How wide is the smoothed trading range including gaps? · [JSON](skills/wilder-atr/examples/input.json) |

## Financial Analysis

[↑ Index](#all-100-skills) · [Copy a prompt](docs/prompts.md#financial-analysis) · `python wss.py list --category financial`

| Skill | Question & input |
| :--- | :--- |
| [Balance Sheet Check](skills/balance-sheet-check/SKILL.md)<br>`balance-sheet-check` | Do assets equal liabilities plus equity within tolerance? · [JSON](skills/balance-sheet-check/examples/input.json) |
| [Break-Even and Target Volume](skills/break-even-volume/SKILL.md)<br>`break-even-volume` | How many units cover costs or reach the profit target? · [JSON](skills/break-even-volume/examples/input.json) |
| [Cash Conversion Cycle](skills/cash-conversion-cycle/SKILL.md)<br>`cash-conversion-cycle` | How much cash does one fewer collection day release? · [JSON](skills/cash-conversion-cycle/examples/input.json) |
| [Cash Flow Reconciliation](skills/cash-flow-reconciliation/SKILL.md)<br>`cash-flow-reconciliation` | Which cash movements explain the closing balance? · [JSON](skills/cash-flow-reconciliation/examples/input.json) |
| [Constant Currency Growth](skills/constant-currency-growth/SKILL.md)<br>`constant-currency-growth` | How much sales growth came from currency translation? · [JSON](skills/constant-currency-growth/examples/input.json) |
| [Debt Service Coverage](skills/debt-service-coverage/SKILL.md)<br>`debt-service-coverage` | When does available cash fall short of required coverage? · [JSON](skills/debt-service-coverage/examples/input.json) |
| [Deferred Revenue Schedule](skills/deferred-revenue/SKILL.md)<br>`deferred-revenue` | How much prepaid revenue remains after each release? · [JSON](skills/deferred-revenue/examples/input.json) |
| [DuPont Return on Equity](skills/dupont-roe/SKILL.md)<br>`dupont-roe` | How do margin, turnover and leverage combine into ROE? · [JSON](skills/dupont-roe/examples/input.json) |
| [Earnings Quality Review](skills/earnings-quality/SKILL.md)<br>`earnings-quality` | How closely does operating cash track reported profit? · [JSON](skills/earnings-quality/examples/input.json) |
| [Basic EPS Bridge](skills/eps-bridge/SKILL.md)<br>`eps-bridge` | How much EPS growth came from the change in share count? · [JSON](skills/eps-bridge/examples/input.json) |
| [Fixed Asset Roll-Forward](skills/fixed-asset-bridge/SKILL.md)<br>`fixed-asset-bridge` | Can I reconcile net fixed assets with additions and disposals? · [JSON](skills/fixed-asset-bridge/examples/input.json) |
| [Operating Profit Bridge](skills/operating-profit-bridge/SKILL.md)<br>`operating-profit-bridge` | Did sales, gross margin or expenses move operating profit? · [JSON](skills/operating-profit-bridge/examples/input.json) |
| [Retained Earnings Roll-Forward](skills/retained-earnings/SKILL.md)<br>`retained-earnings` | What dividend would reconcile the reported balances? · [JSON](skills/retained-earnings/examples/input.json) |
| [ROIC and Economic Profit](skills/roic-spread/SKILL.md)<br>`roic-spread` | By how much did ROIC exceed or fall short of the capital cost? · [JSON](skills/roic-spread/examples/input.json) |
| [Segment Revenue Attribution](skills/segment-growth/SKILL.md)<br>`segment-growth` | Which business lines contributed most to revenue growth? · [JSON](skills/segment-growth/examples/input.json) |

## Investment Banking

[↑ Index](#all-100-skills) · [Copy a prompt](docs/prompts.md#investment-banking) · `python wss.py list --category banking`

| Skill | Question & input |
| :--- | :--- |
| [Weighted Cost of Capital](skills/cost-of-capital/SKILL.md)<br>`cost-of-capital` | What do debt and equity each contribute to WACC? · [JSON](skills/cost-of-capital/examples/input.json) |
| [Discounted Cash Flow Valuation](skills/dcf-valuation/SKILL.md)<br>`dcf-valuation` | How sensitive is value per share to a 100 bp shift in WACC? · [JSON](skills/dcf-valuation/examples/input.json) |
| [Enterprise to Equity Bridge](skills/enterprise-equity-bridge/SKILL.md)<br>`enterprise-equity-bridge` | What remains for common shareholders after other claims? · [JSON](skills/enterprise-equity-bridge/examples/input.json) |
| [IPO Proceeds and Dilution](skills/ipo-proceeds/SKILL.md)<br>`ipo-proceeds` | How much cash goes to the issuer versus selling owners? · [JSON](skills/ipo-proceeds/examples/input.json) |
| [Leveraged Buyout Returns](skills/lbo-returns/SKILL.md)<br>`lbo-returns` | How much exit equity came from growth versus debt paydown? · [JSON](skills/lbo-returns/examples/input.json) |
| [Merger EPS Accretion](skills/merger-accretion/SKILL.md)<br>`merger-accretion` | How much pretax synergy keeps the buyer’s EPS flat? · [JSON](skills/merger-accretion/examples/input.json) |
| [Project NPV and Payback](skills/project-npv/SKILL.md)<br>`project-npv` | How long do discounted inflows take to cover the outlay? · [JSON](skills/project-npv/examples/input.json) |
| [Purchase Price Allocation](skills/purchase-price-allocation/SKILL.md)<br>`purchase-price-allocation` | How much goodwill remains after fair value adjustments? · [JSON](skills/purchase-price-allocation/examples/input.json) |
| [Sum of the Parts Valuation](skills/sum-of-parts/SKILL.md)<br>`sum-of-parts` | What are the divisions worth after central costs? · [JSON](skills/sum-of-parts/examples/input.json) |
| [Peer Multiple Valuation](skills/trading-comparables/SKILL.md)<br>`trading-comparables` | Which peers qualify and what valuation range do they imply? · [JSON](skills/trading-comparables/examples/input.json) |

## Risk Management

[↑ Index](#all-100-skills) · [Copy a prompt](docs/prompts.md#risk-management) · `python wss.py list --category risk`

| Skill | Question & input |
| :--- | :--- |
| [Bond duration and repricing](skills/bond-duration/SKILL.md)<br>`bond-duration` | How close is the duration estimate to exact repricing? · [JSON](skills/bond-duration/examples/input.json) |
| [Historical expected shortfall](skills/expected-shortfall/SKILL.md)<br>`expected-shortfall` | What is the average loss in the worst fraction of outcomes? · [JSON](skills/expected-shortfall/examples/input.json) |
| [Historical value at risk](skills/historical-var/SKILL.md)<br>`historical-var` | How many observed losses exceeded the historical cutoff? · [JSON](skills/historical-var/examples/input.json) |
| [Liquidation timeline](skills/liquidity-horizon/SKILL.md)<br>`liquidity-horizon` | How many sessions would liquidation take at lower volume? · [JSON](skills/liquidity-horizon/examples/input.json) |
| [Margin account cushion](skills/margin-cushion/SKILL.md)<br>`margin-cushion` | How much maintenance cushion remains after a price shock? · [JSON](skills/margin-cushion/examples/input.json) |
| [Simulated terminal loss](skills/monte-carlo-loss/SKILL.md)<br>`monte-carlo-loss` | How close is the simulated loss rate to the model probability? · [JSON](skills/monte-carlo-loss/examples/input.json) |
| [European option Greeks](skills/option-greeks/SKILL.md)<br>`option-greeks` | How sensitive is a European option to spot, time and volatility? · [JSON](skills/option-greeks/examples/input.json) |
| [Gaussian value at risk](skills/parametric-var/SKILL.md)<br>`parametric-var` | What loss threshold does a normal model imply for this horizon? · [JSON](skills/parametric-var/examples/input.json) |
| [Position sizing under a loss budget](skills/position-sizing/SKILL.md)<br>`position-sizing` | Which cap limits whole lots under a stop and trading costs? · [JSON](skills/position-sizing/examples/input.json) |
| [Portfolio shock attribution](skills/stress-test/SKILL.md)<br>`stress-test` | Which positions cushioned the loss in a joint price shock? · [JSON](skills/stress-test/examples/input.json) |

## Portfolio Management

[↑ Index](#all-100-skills) · [Copy a prompt](docs/prompts.md#portfolio-management) · `python wss.py list --category portfolio`

| Skill | Question & input |
| :--- | :--- |
| [Money-weighted return on dated flows](skills/dated-irr/SKILL.md)<br>`dated-irr` | What annual return matches the dated deposits and payouts? · [JSON](skills/dated-irr/examples/input.json) |
| [Dividend cash calendar](skills/dividend-calendar/SKILL.md)<br>`dividend-calendar` | How much dividend cash arrives each month after withholding? · [JSON](skills/dividend-calendar/examples/input.json) |
| [Two-asset minimum variance](skills/minimum-variance/SKILL.md)<br>`minimum-variance` | How does the least volatile mix compare with a 50/50 split? · [JSON](skills/minimum-variance/examples/input.json) |
| [Brinson performance attribution](skills/performance-attribution/SKILL.md)<br>`performance-attribution` | Did allocation, selection or interaction drive excess return? · [JSON](skills/performance-attribution/examples/input.json) |
| [Portfolio concentration](skills/portfolio-concentration/SKILL.md)<br>`portfolio-concentration` | How many equal positions would give the same concentration? · [JSON](skills/portfolio-concentration/examples/input.json) |
| [Rebalanced and drifting portfolios](skills/portfolio-returns/SKILL.md)<br>`portfolio-returns` | What did rebalancing change in return and turnover? · [JSON](skills/portfolio-returns/examples/input.json) |
| [Cash-aware rebalancing](skills/rebalance-plan/SKILL.md)<br>`rebalance-plan` | What trades reach the target mix after a deposit or withdrawal? · [JSON](skills/rebalance-plan/examples/input.json) |
| [Asset risk contributions](skills/risk-contribution/SKILL.md)<br>`risk-contribution` | Which assets add to or offset portfolio volatility? · [JSON](skills/risk-contribution/examples/input.json) |
| [Time-weighted performance](skills/time-weighted-return/SKILL.md)<br>`time-weighted-return` | How did the portfolio perform after stripping out cash flows? · [JSON](skills/time-weighted-return/examples/input.json) |
| [Benchmark tracking error](skills/tracking-error/SKILL.md)<br>`tracking-error` | How variable were returns relative to the benchmark? · [JSON](skills/tracking-error/examples/input.json) |

## Crypto Research

[↑ Index](#all-100-skills) · [Copy a prompt](docs/prompts.md#crypto-research) · `python wss.py list --category crypto`

| Skill | Question & input |
| :--- | :--- |
| [Perpetual Funding Ledger](skills/crypto-funding/SKILL.md)<br>`crypto-funding` | How did signed funding payments and fees change net P&L? · [JSON](skills/crypto-funding/examples/input.json) |
| [Crypto Futures Term Structure](skills/crypto-futures-basis/SKILL.md)<br>`crypto-futures-basis` | How does annualized basis vary by expiry? · [JSON](skills/crypto-futures-basis/examples/input.json) |
| [Ethereum Execution Fee Budget](skills/crypto-gas-budget/SKILL.md)<br>`crypto-gas-budget` | How much of the gas budget went to the burn and the tip? · [JSON](skills/crypto-gas-budget/examples/input.json) |
| [Liquidity Provider vs Holding](skills/crypto-lp-divergence/SKILL.md)<br>`crypto-lp-divergence` | What fees would close the gap between pooling and holding? · [JSON](skills/crypto-lp-divergence/examples/input.json) |
| [Stablecoin Peg Excursions](skills/crypto-peg-monitor/SKILL.md)<br>`crypto-peg-monitor` | How long did the price stay outside the peg tolerance? · [JSON](skills/crypto-peg-monitor/examples/input.json) |
| [Constant-Product Swap Analysis](skills/crypto-pool-swap/SKILL.md)<br>`crypto-pool-swap` | How far below spot did the swap execute after fees? · [JSON](skills/crypto-pool-swap/examples/input.json) |
| [Staking Rewards vs Supply Growth](skills/crypto-staking-dilution/SKILL.md)<br>`crypto-staking-dilution` | Did rewards keep pace with supply growth after charges? · [JSON](skills/crypto-staking-dilution/examples/input.json) |
| [Token Unlock Calendar](skills/crypto-token-unlocks/SKILL.md)<br>`crypto-token-unlocks` | Which month adds the most tokens to circulating supply? · [JSON](skills/crypto-token-unlocks/examples/input.json) |
| [Token Float and Dilution Scenarios](skills/crypto-token-valuation/SKILL.md)<br>`crypto-token-valuation` | How much must market value grow to keep price flat? · [JSON](skills/crypto-token-valuation/examples/input.json) |
| [Cross-Venue Premium Audit](skills/crypto-venue-premium/SKILL.md)<br>`crypto-venue-premium` | How much of the quoted premium survived fees and transfers? · [JSON](skills/crypto-venue-premium/examples/input.json) |

## Market Intelligence

[↑ Index](#all-100-skills) · [Copy a prompt](docs/prompts.md#market-intelligence) · `python wss.py list --category market`

| Skill | Question & input |
| :--- | :--- |
| [Earnings surprise decomposition](skills/earnings-surprise/SKILL.md)<br>`earnings-surprise` | Did revenue and EPS beat consensus in the same quarter? · [JSON](skills/earnings-surprise/examples/input.json) |
| [Analyst estimate revisions](skills/estimate-revisions/SKILL.md)<br>`estimate-revisions` | How many analysts raised estimates, and did forecasts converge? · [JSON](skills/estimate-revisions/examples/input.json) |
| [Disclosure change review](skills/filing-diff/SKILL.md)<br>`filing-diff` | Which paragraphs appeared or disappeared between filings? · [JSON](skills/filing-diff/examples/input.json) |
| [Foreign currency return bridge](skills/fx-translation/SKILL.md)<br>`fx-translation` | How much of the home return came from the currency move? · [JSON](skills/fx-translation/examples/input.json) |
| [Guidance range revisions](skills/guidance-revision/SKILL.md)<br>`guidance-revision` | How did the midpoint and width of guidance change? · [JSON](skills/guidance-revision/examples/input.json) |
| [Market breadth and volume](skills/market-breadth/SKILL.md)<br>`market-breadth` | Do advancing stocks also account for most of the volume? · [JSON](skills/market-breadth/examples/input.json) |
| [Institutional holdings changes](skills/ownership-changes/SKILL.md)<br>`ownership-changes` | Which reported positions were new, larger, smaller or gone? · [JSON](skills/ownership-changes/examples/input.json) |
| [Point-in-time SEC facts](skills/sec-facts/SKILL.md)<br>`sec-facts` | Which value had the company filed by the cutoff date? · [JSON](skills/sec-facts/examples/input.json) |
| [Sector leadership changes](skills/sector-rotation/SKILL.md)<br>`sector-rotation` | Which sectors gained rank or moved into the lead? · [JSON](skills/sector-rotation/examples/input.json) |
| [Yield curve shifts](skills/yield-curve/SKILL.md)<br>`yield-curve` | Did the 2s10s slope steepen, flatten or invert? · [JSON](skills/yield-curve/examples/input.json) |

[↑ Index](#all-100-skills) · [Worked examples](examples/README.md) · [Wall Street Skills](README.md)
