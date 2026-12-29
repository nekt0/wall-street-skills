# Wall Street Skills

**100 runnable finance skills for Codex and Claude Code.** Each folder contains an agent guide, a Python calculator and sample data. Pick one folder or run the whole collection locally.

[Browse all 100 skills](CATALOG.md) · [Apple 10-K walkthrough](examples/README.md) · [Install in a project](#install-in-a-project) · [Methods and sources](SOURCES.md)

> **Try this question.** Apple's FY2024 revenue rose by $7.750 billion. How much came from Services?
>
> Services grew by $10.969 billion while Products fell by $3.219 billion. The [input file](examples/apple-fy2024.json) reproduces the bridge and five more checks from the [filed 10-K](https://www.sec.gov/Archives/edgar/data/320193/000032019324000123/aapl-20240928.htm).

```sh
python wss.py batch examples/apple-fy2024.json
```

Use **Python 3.10+** in the extracted repository. No pip packages, account, API key or network access required for the calculations. The CLI works without an AI subscription. On Windows, you can substitute `py -3` for `python`.

## Pick a job

| Area | Skills | Try these |
| --- | ---: | --- |
| [Quant Research](CATALOG.md#quant-research) | 20 | [Next-open backtest](skills/moving-average-backtest/SKILL.md) · [Rank IC](skills/rank-ic/SKILL.md) · [Walk-forward splits](skills/walk-forward-split/SKILL.md) |
| [Trading](CATALOG.md#trading) | 15 | [VWAP execution](skills/execution-vwap/SKILL.md) · [Order book sweep](skills/book-sweep/SKILL.md) · [Paper ledger](skills/paper-ledger/SKILL.md) |
| [Financial Analysis](CATALOG.md#financial-analysis) | 15 | [Earnings quality](skills/earnings-quality/SKILL.md) · [ROIC spread](skills/roic-spread/SKILL.md) · [EPS bridge](skills/eps-bridge/SKILL.md) |
| [Investment Banking](CATALOG.md#investment-banking) | 10 | [DCF valuation](skills/dcf-valuation/SKILL.md) · [Merger accretion](skills/merger-accretion/SKILL.md) · [LBO returns](skills/lbo-returns/SKILL.md) |
| [Risk Management](CATALOG.md#risk-management) | 10 | [Monte Carlo](skills/monte-carlo-loss/SKILL.md) · [Option Greeks](skills/option-greeks/SKILL.md) · [Shock analysis](skills/stress-test/SKILL.md) |
| [Portfolio Management](CATALOG.md#portfolio-management) | 10 | [Risk contributions](skills/risk-contribution/SKILL.md) · [Rebalancing](skills/rebalance-plan/SKILL.md) · [Performance attribution](skills/performance-attribution/SKILL.md) |
| [Crypto Research](CATALOG.md#crypto-research) | 10 | [Funding payments](skills/crypto-funding/SKILL.md) · [Token unlocks](skills/crypto-token-unlocks/SKILL.md) · [LP divergence](skills/crypto-lp-divergence/SKILL.md) |
| [Market Intelligence](CATALOG.md#market-intelligence) | 10 | [SEC facts](skills/sec-facts/SKILL.md) · [Filing changes](skills/filing-diff/SKILL.md) · [Yield curve](skills/yield-curve/SKILL.md) |

## Run a skill

```sh
python wss.py list --category banking
python wss.py show dcf-valuation
python wss.py demo dcf-valuation
```

The DCF demo uses two annual cash flows, a 10% discount rate and zero perpetual growth. The model produces an enterprise value of 1,200, equity value of 1,000 and **20.00 per share**. Raising the discount rate by one percentage point brings the model to **17.80** per share.

To change the assumptions, save the following as `my-case.json`. Use consistent scales, for example millions of dollars and millions of shares.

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

You should get **25.78** per share, or **21.85** with WACC one percentage point higher. Inputs are hypothetical. The calculator does not fetch a valuation or quote. Use `-` instead of a filename to read JSON from standard input.

## Use your own CSV

```sh
python wss.py prices examples/prices.csv --window 3 --periods-per-year 252 --fee-bps 10
```

This runs four skills on one file. It measures the underlying's drawdown, annualized rolling volatility and session performance, then runs a next-open moving-average backtest with a same-window buy-and-hold benchmark. The fee is charged on **each** entry and exit.

Use a UTF-8 CSV with `timestamp,open,close`. Dates must increase. Use YYYY-MM-DD or ISO timestamps with an explicit UTC offset. Supply positive, consistently adjusted prices and at least one more bar than the window. Check gaps and sampling frequency yourself. See [the worked example](examples/README.md#price-history).

## Install in a project

Start in this repository. Replace `../my-project` with an existing destination project. Preview the copy first if desired.

```sh
python wss.py install codex dcf-valuation stress-test --project ../my-project --dry-run
python wss.py install codex dcf-valuation stress-test --project ../my-project
python wss.py install claude stress-test --project ../my-project
python wss.py install claude --category quant --project ../my-project
```

To copy the entire collection, choose just the command for your client.

```sh
python wss.py install codex --all --project ../my-project
python wss.py install claude --all --project ../my-project
```

The installer copies only the selected directories into your project's [Codex skills folder](https://learn.chatgpt.com/docs/build-skills) (`.agents/skills`) or [Claude Code skills folder](https://code.claude.com/docs/en/skills) (`.claude/skills`). It skips identical installs and rejects conflicting files before copying. It leaves account and global settings alone.

You can also copy one complete folder such as [dcf-valuation](skills/dcf-valuation) by hand. Its script runs on its own.

```sh
python skills/dcf-valuation/scripts/run.py skills/dcf-valuation/examples/input.json
```

Open your destination project in your agent. Try explicitly naming the installed skill in a new session.

**Codex**

> Use $dcf-valuation. My five annual FCFF estimates are 40, 44, 49, 52 and 54 million dollars. WACC is 9.5%, growth is 3%, net debt is $80m and I have 25m diluted shares. Run the script. Explain how much of the value comes from the terminal period and the effect of a 1 percentage point increase in WACC.

**Claude Code**

> /stress-test My portfolio equity is $10,000. My long and short exposures are [5000, -2000, 3000] dollars. Model simultaneous moves of [-10%, -10%, +2%]. Run the local script and reconcile the offset from the short position.

Client access, model costs and permission to run local tools depend on your own setup. Pasting a repository URL alone does not install skills in a chat.

## What happens to my data?

The calculators read local data and print JSON. They contain no broker integration, remote data feed or analytics. Using a hosted AI assistant to prepare inputs can expose the text or files you share with that provider. Keep account identifiers, API keys and wallet secrets out of prompts and inputs.

The sample in each skill is synthetic. The separate Apple walkthrough uses historical filing figures. A model output is conditional on its inputs. Review the assumptions before using it for a decision.

## Verify this checkout

```sh
python -m unittest discover -s tests -q
python tests/isolated.py
```

The first suite tests known results, changed inputs, invalid data, financial identities and installation behavior. The second installs into two temporary projects and executes all 100 examples in both layouts using isolated Python processes. It requires no account or model calls.

Built by [@Nekt_0](https://x.com/Nekt_0).
