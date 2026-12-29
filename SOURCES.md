# Method notes and sources

Every skill includes its own calculation conventions and failure cases in `SKILL.md`. These references explain definitions and inputs. External services are never called by the scripts. No publisher endorsement is implied.

## Quant research

- [NIST on autocorrelation](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35c.htm), [SciPy on linear regression](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.linregress.html) and [Spearman correlation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.spearmanr.html) give statistical context. Calculators use the Python standard library.
- [Time-ordered validation](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) and [as-of joins](https://pandas.pydata.org/docs/reference/api/pandas.merge_asof.html) illustrate time alignment. The point-in-time skill excludes a release at the exact decision timestamp.
- [HAC covariance](https://www.statsmodels.org/stable/generated/statsmodels.stats.sandwich_covariance.cov_hac.html), [bootstrap intervals](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html) and [multiple testing](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.false_discovery_control.html) provide background. See the individual skills for lag, resampling and correction choices.

## Trading

[Trade strategy and execution](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/trade-strategy-execution), [order types](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/types-orders) and [position size](https://www.cmegroup.com/education/courses/trade-and-risk-management/proper-position-size) inform the execution examples. A simulated price is conditional on the available bars or order book. Match the benchmark and order timestamps.

## Financial analysis and investment banking

[SEC financial statement guide](https://www.sec.gov/about/reports-publications/beginners-guide-financial-statements) covers the statements and their relationships. [Apple's FY2024 10-K](https://www.sec.gov/Archives/edgar/data/320193/000032019324000123/aapl-20240928.htm) is the primary data source for the worked example. The DCF uses end-of-year cash flows to the firm and a perpetuity. See [NYU Stern valuation materials](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/lectures/val.html) and [valuation spreadsheets](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/eqspread.htm).

[IFRS 3](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-3-business-combinations/) and [IAS 33](https://www.ifrs.org/issued-standards/list-of-standards/ias-33-earnings-per-share/) provide background for business combinations and EPS. Simplified examples do not establish accounting compliance.

## Risk and portfolios

[Expected shortfall](https://www.mathworks.com/help/risk/overview-of-expected-shortfall-backtesting.html), [Black–Scholes model](https://www.optionseducation.org/advancedconcepts/black-scholes-formula), [brokerage account types](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/types-brokerage-accounts) and [time-weighted returns](https://www.gipsstandards.org/wp-content/uploads/2021/03/gips-handbook-3rd-edition.pdf#page=333) provide context. Margin rates, annualization and scenarios are supplied by the user. Model conventions are explicit in the corresponding skill.

## Crypto research

[Coinbase funding payments](https://help.coinbase.com/en/prime/derivatives/global-derivatives-perpetual-funding-payments), [Uniswap liquidity provider divergence](https://support.uniswap.org/hc/en-us/articles/20904453751693-What-is-Impermanent-Loss) and [EIP-1559 execution fees](https://eips.ethereum.org/EIPS/eip-1559) provide protocol and market context. Venue conventions, concentrated liquidity, additional execution costs and fee rules can differ. No private keys or wallets are involved.

## Market intelligence

Use [SEC Company Facts](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) for XBRL taxonomy and unit definitions. Review the [Form 13F FAQ](https://www.sec.gov/rules-regulations/staff-guidance/frequently-asked-questions-about-form-13f) before interpreting position changes. [FRED's 10-year minus 2-year series](https://fred.stlouisfed.org/series/T10Y2Y/) illustrates the yield curve slope. [Bank of England exchange rates](https://www.bankofengland.co.uk/statistics/exchange-rates) illustrate why quote direction matters.

## Agent integration

The directories follow the [Agent Skills specification](https://agentskills.io/specification). Project installation paths follow [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills) and [Claude Code skills](https://code.claude.com/docs/en/skills). Client permissions and features vary. The standalone CLI is independent of both.
