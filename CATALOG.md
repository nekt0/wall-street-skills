# All 100 skills

Open a name for the input contract, calculation method and interpretation notes. Each sample runs locally with Python 3.10+.

## Quant Research

| Skill | Use it to | Example |
| --- | --- | --- |
| [`bootstrap-mean`](skills/bootstrap-mean/SKILL.md) | Estimate a percentile confidence interval for the mean of a return or signal series with reproducible circular block resampling. | [JSON](skills/bootstrap-mean/examples/input.json) |
| [`event-study`](skills/event-study/SKILL.md) | Measure cumulative abnormal return and buy-and-hold abnormal return around one dated earnings release or market event. | [JSON](skills/event-study/examples/input.json) |
| [`factor-neutralization`](skills/factor-neutralization/SKILL.md) | Remove industry or sector means from cross-sectional scores and identify groups where neutralization eliminates every signal. | [JSON](skills/factor-neutralization/examples/input.json) |
| [`factor-regression`](skills/factor-regression/SKILL.md) | Estimate an asset’s beta, per-period alpha, residual volatility and explained variance against one aligned return factor. | [JSON](skills/factor-regression/examples/input.json) |
| [`hac-mean`](skills/hac-mean/SKILL.md) | Measure uncertainty in average returns or factor spreads with a Bartlett-weighted autocorrelation-robust standard error. | [JSON](skills/hac-mean/examples/input.json) |
| [`max-drawdown`](skills/max-drawdown/SKILL.md) | Locate the largest peak-to-trough decline on an equity curve and measure the recovery time and outstanding drawdown. | [JSON](skills/max-drawdown/examples/input.json) |
| [`moving-average-backtest`](skills/moving-average-backtest/SKILL.md) | Backtest a long-or-cash close versus moving average rule with next-open fills, fees on both sides and a buy-and-hold comparison. | [JSON](skills/moving-average-backtest/examples/input.json) |
| [`multiple-testing`](skills/multiple-testing/SKILL.md) | Adjust p-values from a family of trading signal tests using the Benjamini–Hochberg procedure and compare discoveries with raw screening. | [JSON](skills/multiple-testing/examples/input.json) |
| [`pairs-hedge`](skills/pairs-hedge/SKILL.md) | Fit a two-asset price hedge on a calibration sample and score a held-out price pair against the historical spread. | [JSON](skills/pairs-hedge/examples/input.json) |
| [`point-in-time-join`](skills/point-in-time-join/SKILL.md) | Attach only previously released data to decision times and flag stale or unavailable values before running a backtest. | [JSON](skills/point-in-time-join/examples/input.json) |
| [`quantile-spread`](skills/quantile-spread/SKILL.md) | Compare equal-weight forward returns for assets with the highest and lowest signal scores on one formation date. | [JSON](skills/quantile-spread/examples/input.json) |
| [`rank-ic`](skills/rank-ic/SKILL.md) | Measure how well one cross-sectional factor ranking agrees with forward returns using Spearman correlation with average tie ranks. | [JSON](skills/rank-ic/examples/input.json) |
| [`regime-transitions`](skills/regime-transitions/SKILL.md) | Measure observed down, flat and up return-state transitions and the frequency of consecutive same-state observations. | [JSON](skills/regime-transitions/examples/input.json) |
| [`return-autocorrelation`](skills/return-autocorrelation/SKILL.md) | Estimate the autocorrelation function of a return series and identify the strongest absolute lag in a specified range. | [JSON](skills/return-autocorrelation/examples/input.json) |
| [`reversion-half-life`](skills/reversion-half-life/SKILL.md) | Estimate AR(1) persistence, equilibrium and shock half-life for a spread, including oscillating and nonstationary cases. | [JSON](skills/reversion-half-life/examples/input.json) |
| [`rolling-volatility`](skills/rolling-volatility/SKILL.md) | Build a rolling annualized return-volatility series and place the latest estimate in its own historical distribution. | [JSON](skills/rolling-volatility/examples/input.json) |
| [`rolling-zscore`](skills/rolling-zscore/SKILL.md) | Flag unusual observations in a time series by comparing each value strictly against the preceding window. | [JSON](skills/rolling-zscore/examples/input.json) |
| [`skip-momentum`](skills/skip-momentum/SKILL.md) | Separate earlier price momentum from the most recent return by excluding a specified number of trailing periods. | [JSON](skills/skip-momentum/examples/input.json) |
| [`volatility-target`](skills/volatility-target/SKILL.md) | Replay a capped inverse-volatility exposure rule using previously available forecasts and subsequent realized returns. | [JSON](skills/volatility-target/examples/input.json) |
| [`walk-forward-split`](skills/walk-forward-split/SKILL.md) | Generate chronological expanding training windows and disjoint test windows with a gap to reduce label overlap. | [JSON](skills/walk-forward-split/examples/input.json) |

## Trading

| Skill | Use it to | Example |
| --- | --- | --- |
| [`auction-cross`](skills/auction-cross/SKILL.md) | Reconstruct a simplified single-price call auction from bid and offer ladders. Use to explain matched size, imbalance and ties at the clearing price. | [JSON](skills/auction-cross/examples/input.json) |
| [`book-sweep`](skills/book-sweep/SKILL.md) | Replay how a hypothetical marketable limit order consumes displayed depth. Use to inspect partial fills, average price and book impact against the best level. | [JSON](skills/book-sweep/examples/input.json) |
| [`bracket-replay`](skills/bracket-replay/SKILL.md) | Replay a long trade with a fixed stop and profit target on OHLC bars. Use to bound ambiguous exits and account for opening gaps. | [JSON](skills/bracket-replay/examples/input.json) |
| [`breakout-audit`](skills/breakout-audit/SKILL.md) | Check how often prior-channel breaks were followed by continuation. Use for close-to-close event studies of upside and downside breaks. | [JSON](skills/breakout-audit/examples/input.json) |
| [`depth-imbalance`](skills/depth-imbalance/SKILL.md) | Compare top-of-book pressure with cumulative depth across price levels. Use to explain when the size-weighted midpoint differs from the quoted midpoint. | [JSON](skills/depth-imbalance/examples/input.json) |
| [`execution-vwap`](skills/execution-vwap/SKILL.md) | Compare a buy or sell program with market VWAP over the same window. Use for post-trade execution review when both prints and fills are available. | [JSON](skills/execution-vwap/examples/input.json) |
| [`fill-reconciliation`](skills/fill-reconciliation/SKILL.md) | Compare broker fills against an internal blotter by execution ID. Use to identify missing or mismatched quantities, prices and fees for one instrument. | [JSON](skills/fill-reconciliation/examples/input.json) |
| [`implementation-shortfall`](skills/implementation-shortfall/SKILL.md) | Break an order's total cost into decision delay, execution slippage, missed quantity and fees. Use with a completed or partially filled order and a final valuation mark. | [JSON](skills/implementation-shortfall/examples/input.json) |
| [`paper-ledger`](skills/paper-ledger/SKILL.md) | Rebuild a long-only cash account from chronological whole-share fills. Use to reconcile cash, inventory and realized versus unrealized P&L under moving-average cost. | [JSON](skills/paper-ledger/examples/input.json) |
| [`round-trip-costs`](skills/round-trip-costs/SKILL.md) | Solve the break-even exit for a cash long after per-side commissions and fixed ticket charges. Use to reconcile a closed position to its actual net return. | [JSON](skills/round-trip-costs/examples/input.json) |
| [`session-attribution`](skills/session-attribution/SKILL.md) | Split a price path into overnight gaps and intraday moves. Use to quantify when a continuously held position gained or lost value. | [JSON](skills/session-attribution/examples/input.json) |
| [`spread-audit`](skills/spread-audit/SKILL.md) | Audit fill quality against prevailing quotes for a single order side. Use when each execution has a synchronized bid and ask. | [JSON](skills/spread-audit/examples/input.json) |
| [`trade-expectancy`](skills/trade-expectancy/SKILL.md) | Evaluate a series of completed trades in cash and initial risk units. Use to separate hit rate, payoff asymmetry, fees and consecutive losses. | [JSON](skills/trade-expectancy/examples/input.json) |
| [`volume-schedule`](skills/volume-schedule/SKILL.md) | Construct an integer-lot paper execution schedule from forecast volume buckets. Use to audit rounding, timing and participation before simulating costs. | [JSON](skills/volume-schedule/examples/input.json) |
| [`wilder-atr`](skills/wilder-atr/SKILL.md) | Measure gap-aware trading ranges from high, low and close bars. Use for a Wilder-smoothed ATR path with explicit warm-up. | [JSON](skills/wilder-atr/examples/input.json) |

## Financial Analysis

| Skill | Use it to | Example |
| --- | --- | --- |
| [`balance-sheet-check`](skills/balance-sheet-check/SKILL.md) | Reconcile assets to liabilities and equity and quantify short-term liquidity. Use to check a balance sheet transcription before modeling. | [JSON](skills/balance-sheet-check/examples/input.json) |
| [`break-even-volume`](skills/break-even-volume/SKILL.md) | Model unit contribution, break-even volume, safety margin and units needed to hit an operating profit target. Use for single-product cost-volume planning. | [JSON](skills/break-even-volume/examples/input.json) |
| [`cash-conversion-cycle`](skills/cash-conversion-cycle/SKILL.md) | Break a working capital cycle into customer collection, inventory and supplier payment days. Estimate the cash impact of one fewer collection day. | [JSON](skills/cash-conversion-cycle/examples/input.json) |
| [`cash-flow-reconciliation`](skills/cash-flow-reconciliation/SKILL.md) | Trace opening cash to the reported closing balance across operating, investing, financing and translation movements. Use to isolate unmatched cash changes. | [JSON](skills/cash-flow-reconciliation/examples/input.json) |
| [`constant-currency-growth`](skills/constant-currency-growth/SKILL.md) | Separate local revenue changes from currency translation effects across regions. Use when management discusses growth at constant exchange rates. | [JSON](skills/constant-currency-growth/examples/input.json) |
| [`debt-service-coverage`](skills/debt-service-coverage/SKILL.md) | Test scheduled principal and interest against cash available for debt service and a minimum DSCR. Use to find the tightest payment period and cash shortfalls. | [JSON](skills/debt-service-coverage/examples/input.json) |
| [`deferred-revenue`](skills/deferred-revenue/SKILL.md) | Roll a prepaid contract liability through new deferrals and recognized revenue. Use to flag impossible releases and reconcile an ending deferred revenue balance. | [JSON](skills/deferred-revenue/examples/input.json) |
| [`dupont-roe`](skills/dupont-roe/SKILL.md) | Decompose common shareholder ROE into margin, asset turnover and leverage. Use to explain whether returns depend on operating efficiency or financial leverage. | [JSON](skills/dupont-roe/examples/input.json) |
| [`earnings-quality`](skills/earnings-quality/SKILL.md) | Compare reported profit with operating cash, asset-scaled accruals and post-investment cash generation over time. Use to investigate a profit and cash divergence. | [JSON](skills/earnings-quality/examples/input.json) |
| [`eps-bridge`](skills/eps-bridge/SKILL.md) | Separate changes in basic earnings per share into common earnings and weighted share count effects. Use to investigate apparent EPS gains after share repurchases. | [JSON](skills/eps-bridge/examples/input.json) |
| [`fixed-asset-bridge`](skills/fixed-asset-bridge/SKILL.md) | Rebuild net property, plant and equipment from additions, depreciation, disposals and impairments. Use to explain the gap between additions and cash capex. | [JSON](skills/fixed-asset-bridge/examples/input.json) |
| [`operating-profit-bridge`](skills/operating-profit-bridge/SKILL.md) | Explain an operating profit change through sales, gross margin and operating expense effects. Use to trace margin compression or operating leverage. | [JSON](skills/operating-profit-bridge/examples/input.json) |
| [`retained-earnings`](skills/retained-earnings/SKILL.md) | Tie the retained earnings movement to period profit, declared dividends and other equity adjustments. Use to find a missing distribution or restatement. | [JSON](skills/retained-earnings/examples/input.json) |
| [`roic-spread`](skills/roic-spread/SKILL.md) | Reconcile operating income to after-tax return on invested capital and the capital charge. Use to measure the spread over a specified cost of capital. | [JSON](skills/roic-spread/examples/input.json) |
| [`segment-growth`](skills/segment-growth/SKILL.md) | Attribute consolidated revenue growth to business segments and consolidation adjustments. Use to distinguish a large growth driver from a fast-growing small unit. | [JSON](skills/segment-growth/examples/input.json) |

## Investment Banking

| Skill | Use it to | Example |
| --- | --- | --- |
| [`cost-of-capital`](skills/cost-of-capital/SKILL.md) | Estimate the weighted average cost of capital from market financing weights, CAPM equity cost and an after-tax borrowing rate. Use to document assumptions behind an FCFF discount rate. | [JSON](skills/cost-of-capital/examples/input.json) |
| [`dcf-valuation`](skills/dcf-valuation/SKILL.md) | Value an operating business from annual unlevered cash flows using a terminal growth model. Use to test how WACC and net debt affect an implied per-share value. | [JSON](skills/dcf-valuation/examples/input.json) |
| [`enterprise-equity-bridge`](skills/enterprise-equity-bridge/SKILL.md) | Reconcile consolidated enterprise value to common equity and diluted value per share. Use to quantify debt, preferred claims, minority interests and excess cash adjustments. | [JSON](skills/enterprise-equity-bridge/examples/input.json) |
| [`ipo-proceeds`](skills/ipo-proceeds/SKILL.md) | Separate cash raised by the issuer from shares sold by existing owners in an offering. Use to estimate net proceeds, ownership dilution and post-offer equity capitalization. | [JSON](skills/ipo-proceeds/examples/input.json) |
| [`lbo-returns`](skills/lbo-returns/SKILL.md) | Model a sponsor equity investment, annual debt paydown and exit proceeds. Use to separate EBITDA growth, exit multiple changes and debt reduction in a simplified LBO. | [JSON](skills/lbo-returns/examples/input.json) |
| [`merger-accretion`](skills/merger-accretion/SKILL.md) | Model the full-year earnings per share effect of a debt and stock financed acquisition. Use to solve for pretax synergies required for EPS neutrality. | [JSON](skills/merger-accretion/examples/input.json) |
| [`project-npv`](skills/project-npv/SKILL.md) | Discount a conventional investment project and solve for its internal rate of return and discounted payback. Use for a single initial outlay followed by annual inflows. | [JSON](skills/project-npv/examples/input.json) |
| [`purchase-price-allocation`](skills/purchase-price-allocation/SKILL.md) | Build a simplified full acquisition bridge from identifiable net book assets to fair value and residual goodwill. Use to test the effect of taxable asset step-ups on the opening balance sheet. | [JSON](skills/purchase-price-allocation/examples/input.json) |
| [`sum-of-parts`](skills/sum-of-parts/SKILL.md) | Value business units at separate operating multiples and reconcile the group equity residual. Use for multi-division businesses with different earnings profiles and central overhead. | [JSON](skills/sum-of-parts/examples/input.json) |
| [`trading-comparables`](skills/trading-comparables/SKILL.md) | Build a peer EV to EBITDA valuation range with transparent exclusions. Use for a relative valuation from aligned peer and target operating earnings. | [JSON](skills/trading-comparables/examples/input.json) |

## Risk Management

| Skill | Use it to | Example |
| --- | --- | --- |
| [`bond-duration`](skills/bond-duration/SKILL.md) | Price a fixed-rate bullet bond on a coupon date and estimate interest rate risk using Macaulay duration, modified duration, DV01 and exact shock repricing. | [JSON](skills/bond-duration/examples/input.json) |
| [`expected-shortfall`](skills/expected-shortfall/SKILL.md) | Average the worst empirical portfolio losses over an exact tail probability, including fractional weight on a boundary observation. | [JSON](skills/expected-shortfall/examples/input.json) |
| [`historical-var`](skills/historical-var/SKILL.md) | Measure an empirical portfolio-loss quantile from observed returns, including how many historical losses strictly exceeded the cutoff. | [JSON](skills/historical-var/examples/input.json) |
| [`liquidity-horizon`](skills/liquidity-horizon/SKILL.md) | Estimate how many sessions a hypothetical sale needs under a volume participation cap and a stressed volume haircut. | [JSON](skills/liquidity-horizon/examples/input.json) |
| [`margin-cushion`](skills/margin-cushion/SKILL.md) | Measure a long margin account's equity, maintenance excess, modeled call threshold and funding deficit after a price shock. | [JSON](skills/margin-cushion/examples/input.json) |
| [`monte-carlo-loss`](skills/monte-carlo-loss/SKILL.md) | Simulate terminal portfolio losses under a seeded lognormal model and compare simulated loss probability and expected wealth with analytical benchmarks. | [JSON](skills/monte-carlo-loss/examples/input.json) |
| [`option-greeks`](skills/option-greeks/SKILL.md) | Value a European call or put and measure spot, volatility, time and rate sensitivities under the Black–Scholes–Merton model with continuous yield. | [JSON](skills/option-greeks/examples/input.json) |
| [`parametric-var`](skills/parametric-var/SKILL.md) | Estimate normal-model value at risk and tail mean across a specified horizon from a single-period return mean and volatility. | [JSON](skills/parametric-var/examples/input.json) |
| [`position-sizing`](skills/position-sizing/SKILL.md) | Model a proposed long or short trade against a cash risk budget, a stop, round-trip costs and a gross exposure cap. Use for scenario sizing in whole lots. | [JSON](skills/position-sizing/examples/input.json) |
| [`stress-test`](skills/stress-test/SKILL.md) | Apply a simultaneous price shock to signed portfolio exposures and identify the positions that amplify or offset the modeled loss. | [JSON](skills/stress-test/examples/input.json) |

## Portfolio Management

| Skill | Use it to | Example |
| --- | --- | --- |
| [`dated-irr`](skills/dated-irr/SKILL.md) | Calculate an annual money-weighted return for irregular contributions followed by distributions using actual days and a 365-day denominator. | [JSON](skills/dated-irr/examples/input.json) |
| [`dividend-calendar`](skills/dividend-calendar/SKILL.md) | Group scheduled dividends by payment month. Estimate gross income, withholding and net cash from per-event eligible shares. | [JSON](skills/dividend-calendar/examples/input.json) |
| [`minimum-variance`](skills/minimum-variance/SKILL.md) | Find the lowest-volatility long-only mix of two assets under a specified correlation and compare it with a 50/50 allocation. | [JSON](skills/minimum-variance/examples/input.json) |
| [`performance-attribution`](skills/performance-attribution/SKILL.md) | Explain a portfolio's one-period excess return by sector allocation, selection and interaction versus its benchmark. | [JSON](skills/performance-attribution/examples/input.json) |
| [`portfolio-concentration`](skills/portfolio-concentration/SKILL.md) | Audit concentration across nonnegative holding values. Compute top exposures, Herfindahl concentration and the effective number of holdings. | [JSON](skills/portfolio-concentration/examples/input.json) |
| [`portfolio-returns`](skills/portfolio-returns/SKILL.md) | Compare a fixed-weight rebalanced portfolio with buy-and-hold on the same asset return panel. Show cumulative wealth, ending weights and one-way turnover. | [JSON](skills/portfolio-returns/examples/input.json) |
| [`rebalance-plan`](skills/rebalance-plan/SKILL.md) | Translate current holding values and an external cash flow into the purchases or sales needed to reach a target mix. | [JSON](skills/rebalance-plan/examples/input.json) |
| [`risk-contribution`](skills/risk-contribution/SKILL.md) | Decompose historical portfolio volatility into signed asset contributions using aligned returns. Use to see which holdings dominate realized risk. | [JSON](skills/risk-contribution/examples/input.json) |
| [`time-weighted-return`](skills/time-weighted-return/SKILL.md) | Separate investment performance from deposits and withdrawals using subperiod valuations and end-of-period external cash flows. | [JSON](skills/time-weighted-return/examples/input.json) |
| [`tracking-error`](skills/tracking-error/SKILL.md) | Measure active return consistency, annualized tracking error, information ratio and benchmark hit rate from matched return histories. | [JSON](skills/tracking-error/examples/input.json) |

## Crypto Research

| Skill | Use it to | Example |
| --- | --- | --- |
| [`crypto-funding`](skills/crypto-funding/SKILL.md) | Reconstruct funding transfers for a linear perpetual position across settlements. Use to reconcile changes in exposure, funding sign and trading P&L. | [JSON](skills/crypto-funding/examples/input.json) |
| [`crypto-futures-basis`](skills/crypto-futures-basis/SKILL.md) | Compare the basis and annualized carry implied by dated crypto futures. Use to separate near-expiry premium from the calendar curve. | [JSON](skills/crypto-futures-basis/examples/input.json) |
| [`crypto-gas-budget`](skills/crypto-gas-budget/SKILL.md) | Audit a standard Ethereum execution fee under a base fee, capped priority fee and gas limit. Use to reconcile actual gas cost with a maximum budget in ETH and fiat. | [JSON](skills/crypto-gas-budget/examples/input.json) |
| [`crypto-lp-divergence`](skills/crypto-lp-divergence/SKILL.md) | Estimate divergence loss relative to holding both assets in a full-range 50/50 liquidity pool. Use to calculate the fee income needed to offset rebalancing. | [JSON](skills/crypto-lp-divergence/examples/input.json) |
| [`crypto-peg-monitor`](skills/crypto-peg-monitor/SKILL.md) | Measure time outside a peg tolerance, the longest excursion and extreme deviations. Use with observed stablecoin prices and actual durations between updates. | [JSON](skills/crypto-peg-monitor/examples/input.json) |
| [`crypto-pool-swap`](skills/crypto-pool-swap/SKILL.md) | Simulate an exact-input swap against a constant-product pool. Use to distinguish fee drag, curve impact and the new pool price. | [JSON](skills/crypto-pool-swap/examples/input.json) |
| [`crypto-staking-dilution`](skills/crypto-staking-dilution/SKILL.md) | Reconcile compounded staking rewards to ownership-share changes. Use when token count grows while the network supply and validator charges also change. | [JSON](skills/crypto-staking-dilution/examples/input.json) |
| [`crypto-token-unlocks`](skills/crypto-token-unlocks/SKILL.md) | Build a monthly token unlock calendar with multiple vesting cliffs and tranche lengths. Use to monitor changes in modeled float and identify the largest unlock. | [JSON](skills/crypto-token-unlocks/examples/input.json) |
| [`crypto-token-valuation`](skills/crypto-token-valuation/SKILL.md) | Compare circulating market value with fully diluted valuation and alternative float scenarios. Use to separate implied price changes from supply expansion. | [JSON](skills/crypto-token-valuation/examples/input.json) |
| [`crypto-venue-premium`](skills/crypto-venue-premium/SKILL.md) | Normalize historical token prices from two quote currencies and reconcile the displayed premium to net proceeds. Use for a retrospective transfer-cost audit. | [JSON](skills/crypto-venue-premium/examples/input.json) |

## Market Intelligence

| Skill | Use it to | Example |
| --- | --- | --- |
| [`earnings-surprise`](skills/earnings-surprise/SKILL.md) | Compare reported versus consensus revenue and EPS, including negative EPS estimates, and describe a mixed earnings release. | [JSON](skills/earnings-surprise/examples/input.json) |
| [`estimate-revisions`](skills/estimate-revisions/SKILL.md) | Measure revision breadth and forecast dispersion in a matched analyst panel for one company, metric and horizon. | [JSON](skills/estimate-revisions/examples/input.json) |
| [`filing-diff`](skills/filing-diff/SKILL.md) | Compare corresponding filing sections paragraph by paragraph and surface added or removed text for a human reviewer. | [JSON](skills/filing-diff/examples/input.json) |
| [`fx-translation`](skills/fx-translation/SKILL.md) | Separate an unhedged foreign asset's home-currency return into local asset performance, FX movement and the interaction term. | [JSON](skills/fx-translation/examples/input.json) |
| [`guidance-revision`](skills/guidance-revision/SKILL.md) | Compare old and new management guidance ranges for the same horizon. Quantify midpoint revisions, change in width and consensus position. | [JSON](skills/guidance-revision/examples/input.json) |
| [`market-breadth`](skills/market-breadth/SKILL.md) | Compare advance-decline breadth with the direction of traded volume across a supplied universe of securities. | [JSON](skills/market-breadth/examples/input.json) |
| [`ownership-changes`](skills/ownership-changes/SKILL.md) | Compare two normalized 13F-style snapshots from one manager. Separate new, exited, increased and reduced reported positions by security ID. | [JSON](skills/ownership-changes/examples/input.json) |
| [`sec-facts`](skills/sec-facts/SKILL.md) | Extract the latest disclosed value of an exact XBRL period and unit from a saved SEC Company Facts JSON as of a filing date. Use to check restatements or avoid future data. | [JSON](skills/sec-facts/examples/input.json) |
| [`sector-rotation`](skills/sector-rotation/SKILL.md) | Rank sector returns versus a common benchmark over two consecutive intervals and identify leadership changes with average ranks for ties. | [JSON](skills/sector-rotation/examples/input.json) |
| [`yield-curve`](skills/yield-curve/SKILL.md) | Measure 2-year, 5-year and 10-year rate moves, the 2s10s slope and the 2s5s10s butterfly across two snapshots. | [JSON](skills/yield-curve/examples/input.json) |
