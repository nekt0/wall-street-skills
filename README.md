<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cover-dark.gif">
  <img src="assets/cover.gif" width="100%" alt="Wall Street Skills — 100 finance skills. The line traces the 12 closing prices in examples/prices.csv.">
</picture>
</p>

<p align="center">
  <strong>100 finance skills for Claude Code and Codex.</strong> Run them locally with Python.<br>
  8 disciplines · Offline · No API keys
</p>

<p align="center">
  <a href="#get-started"><img src="assets/start.png" alt="Run it now" width="134"></a>
  <a href="CATALOG.md"><img src="assets/browse.png" alt="Browse all 100 skills" width="134"></a>
  <a href="#install-for-claude-code"><img src="assets/claude.png" alt="Install for Claude Code" width="134"></a>
  <a href="#install-for-codex"><img src="assets/codex.png" alt="Install for Codex" width="134"></a>
</p>

<picture>
  <source media="(max-width: 600px)" srcset="assets/sweep-small.gif">
  <img src="assets/sweep.gif" width="100%" alt="Visualized book-sweep output. A limit of 99.25 fills 100 of 150 units at an average price of 99.12.">
</picture>

```sh
python wss.py run book-sweep skills/book-sweep/examples/input.json
```

[Order data](skills/book-sweep/examples/input.json) · [Calculation](skills/book-sweep/SKILL.md) · [Run it locally](#get-started)

**Why did 50 units go unfilled?** The buy order takes 40 at 99.00 and 60 at 99.20. The next seller wants 99.50, above the 99.25 limit. Set the limit to 99.50 in the [order file](skills/book-sweep/examples/input.json) and rerun. All 150 units now fit within the limit.

[![Verify finance skills](https://github.com/nekt0/wall-street-skills/actions/workflows/test.yml/badge.svg)](https://github.com/nekt0/wall-street-skills/actions/workflows/test.yml) &nbsp; **Python 3.10+** &nbsp; · &nbsp; [Case studies](#three-financial-questions) &nbsp; · &nbsp; [Use a CSV](#one-csv-four-checks) &nbsp; · &nbsp; [Agent prompts](docs/prompts.md)

## Get started

Start with [Python 3.10 or later](https://www.python.org/downloads/). The CLI uses only the standard library and runs independently of any AI client.

<a href="https://github.com/nekt0/wall-street-skills/archive/refs/heads/main.zip"><img src="assets/zip.png" width="134" alt="Download ZIP"></a>

Extract the archive and open a terminal in the folder containing `wss.py`. Or clone the repository with Git.

```sh
git clone https://github.com/nekt0/wall-street-skills.git
cd wall-street-skills
```

**macOS or Linux**

```sh
python3 wss.py run book-sweep skills/book-sweep/examples/input.json
```

**Windows**

```powershell
py -3 wss.py run book-sweep skills/book-sweep/examples/input.json
```

Expect `filled = 100`, `unfilled = 50` and `average = 99.12`. In the commands below, use the same Python launcher in place of `python`.

<details>
<summary><strong>Try a different limit with one line of JSON</strong></summary>

Raise the limit to 99.50. The remaining 50 units now fill at the third level. This command uses standard input and leaves the file unchanged.

```sh
echo '{"side":"buy","prices":[99,99.2,99.5],"sizes":[40,60,100],"quantity":150,"limit":99.5}' | python wss.py run book-sweep -
```

The new average is about **99.25**. You paid more per unit to complete the order. The model uses a snapshot with no competition for these quantities.

</details>

## Choose your job

| Discipline | Start with a question |
| :--- | :--- |
| [Quant research](CATALOG.md#quant-research) (20) | [Did a release leak into my backtest?](skills/point-in-time-join/SKILL.md) · [Rank IC](skills/rank-ic/SKILL.md) |
| [Trading](CATALOG.md#trading) (15) | [Did I beat VWAP?](skills/execution-vwap/SKILL.md) · [Fill costs](skills/implementation-shortfall/SKILL.md) |
| [Financial analysis](CATALOG.md#financial-analysis) (15) | [What drove EPS growth?](skills/eps-bridge/SKILL.md) · [Earnings quality](skills/earnings-quality/SKILL.md) |
| [Investment banking](CATALOG.md#investment-banking) (10) | [Will the deal dilute EPS?](skills/merger-accretion/SKILL.md) · [DCF](skills/dcf-valuation/SKILL.md) |
| [Risk management](CATALOG.md#risk-management) (10) | [Which position loses most?](skills/stress-test/SKILL.md) · [Expected shortfall](skills/expected-shortfall/SKILL.md) |
| [Portfolio management](CATALOG.md#portfolio-management) (10) | [Which holding drives risk?](skills/risk-contribution/SKILL.md) · [Rebalance](skills/rebalance-plan/SKILL.md) |
| [Crypto research](CATALOG.md#crypto-research) (10) | [Who paid funding?](skills/crypto-funding/SKILL.md) · [Token unlocks](skills/crypto-token-unlocks/SKILL.md) |
| [Market intelligence](CATALOG.md#market-intelligence) (10) | [What changed between filings?](skills/filing-diff/SKILL.md) · [SEC facts](skills/sec-facts/SKILL.md) |

[Browse all 100 skills →](CATALOG.md) &nbsp; Each entry includes a guide, standalone calculator and JSON input.

```sh
python wss.py list volatility
python wss.py list --category banking
python wss.py show dcf-valuation
```

## Install for Claude Code

From this checkout, replace `../my-project` with an **existing** project folder. Choose one line for one skill, the 20 quant skills or the whole library. Add `--dry-run` to preview any install.

```sh
python wss.py install claude book-sweep --project ../my-project
python wss.py install claude --category quant --project ../my-project
python wss.py install claude --all --project ../my-project
```

Open the destination project in [Claude Code](https://code.claude.com/docs/en/skills). With `book-sweep` in `.claude/skills/`, start a new session and try

```text
/book-sweep Run scripts/run.py on examples/input.json in the skill folder.
Show the fills. Rerun with a limit of 99.50 via stdin.
How much does filling the last 50 units change the average price?
```

## Install for Codex

Use your existing project's path in place of `../my-project`. Choose one line. The installer copies the selection into `.agents/skills/`.

```sh
python wss.py install codex book-sweep --project ../my-project
python wss.py install codex --category quant --project ../my-project
python wss.py install codex --all --project ../my-project
```

Open the destination project in a new [Codex](https://learn.chatgpt.com/docs/build-skills) session with `book-sweep` installed.

```text
Use $book-sweep. Run examples/input.json, then reduce the limit to 99.10
via stdin. Compare filled quantity, average price and unfilled quantity.
Keep the original JSON intact.
```

**[Copy a prompt for any of the eight disciplines →](docs/prompts.md)** Each example includes both clients, the input file and an answer you can use to check the result.

## Three financial questions

### What carried Apple's sales growth?

![Services added $10.969 billion. Products lost $3.219 billion. Net sales increased by $7.750 billion.](assets/apple.png)

```sh
python wss.py batch examples/apple-fy2024.json
```

Services alone added more than the entire increase in sales. Products offset **$3.219B** of that growth. The first job returns each contribution as a fraction of prior sales. Multiply by $383.285B to recover the dollar amounts.

Apple reported 52 weeks in FY2024 and 53 in FY2023. This comparison uses reported figures without a week-count adjustment.

[Input](examples/apple-fy2024.json) · [All six checks](examples/README.md) · [Apple 10-K, Item 8](https://www.sec.gov/Archives/edgar/data/320193/000032019324000123/aapl-20240928.htm)

### How much does one percentage point matter?

![Discounted cash flow sensitivity at three rates with the same cash flows.](assets/dcf.png)

```sh
python wss.py run dcf-valuation skills/dcf-valuation/examples/input.json
```

| Discount rate | Value per share | Change from base |
| ---: | ---: | ---: |
| 9% | 22.69 | +2.69 |
| **10%** | **20.00** | **0.00** |
| 11% | 17.80 | −2.20 |

The terminal period accounts for **83.3%** of enterprise value at the base rate. Small changes to the discount rate affect many years of cash flow.

[Input](skills/dcf-valuation/examples/input.json) · [Method](skills/dcf-valuation/SKILL.md) · [Try a five-year forecast](examples/README.md#change-a-valuation)

### Why did a $500 loss cost the portfolio only $240?

![Three positions contribute minus $500, plus $200 and plus $60. Combined loss is $240.](assets/stress.png)

```sh
python wss.py run stress-test skills/stress-test/examples/input.json
```

The $2,000 short has negative exposure. A 10% drop in its price adds $200. The other long adds $60, offsetting $260 of the first position's loss. Portfolio equity falls from $10,000 to **$9,760** (−2.4%).

[Input](skills/stress-test/examples/input.json) · [Shock attribution](skills/stress-test/SKILL.md)

## One CSV, four checks

![Nine-bar comparison after fees. Trend earns 6.96% and buy and hold earns 9.22%.](assets/prices.png)

```sh
python wss.py prices examples/prices.csv --window 3 --periods-per-year 252 --fee-bps 10
```

Run this on your own prices by replacing [prices.csv](examples/prices.csv). The first three bars warm up the moving average. Both strategies use the same **nine** scored bars and pay 10 basis points on each entry and exit.

| Check | Result |
| --- | --- |
| Peak to trough | The underlying falls 10.81% from 111 to 99. |
| Rolling volatility | The last three close-to-close returns give 10.00% annualized volatility. |
| Session returns | Overnight growth of 4.07% compounds with 11.46% intraday growth to give 16.00%. |
| Next-open backtest | Two round trips earn 6.96% net. Buy and hold earns 9.22% net. |

For your own data, use a UTF-8 CSV with `timestamp,open,close` and at least one more row than the window. Keep prices positive and consistently adjusted. Sort timestamps from earliest to latest. Use dates or ISO timestamps with UTC offsets. Check missing sessions and set the annualization factor for your frequency.

[Backtest assumptions and timing](examples/README.md#price-history) · [Moving-average code](skills/moving-average-backtest/scripts/run.py)

## How it works

![An agent uses SKILL.md to prepare input. The CLI takes an input file directly. Both call the skill's Python code and return JSON.](assets/flow.png)

One folder is enough. You can copy [book-sweep](skills/book-sweep) and run the script independently. From the repository root, try

```sh
python skills/book-sweep/scripts/run.py skills/book-sweep/examples/input.json
```

<details>
<summary><strong>Can I use my own inputs?</strong></summary>

Use `python wss.py show book-sweep` to read the input contract. Save your copy outside the skill directory and run `python wss.py run book-sweep my-case.json`. Use `-` instead of a filename to read standard input. For multiple jobs, follow the [batch format](examples/README.md#make-a-batch).

</details>

<details>
<summary><strong>What if the installer finds a local edit?</strong></summary>

The installer checks the whole selection before copying, skips identical folders and stops at conflicts. Back up local changes and compare the folders before retrying. Installation is project-local. Sharing a repository URL in a chat does not install anything.

</details>

<details>
<summary><strong>Do I need an account, API keys or a data subscription?</strong></summary>

The calculators run offline on your files. Each skill ships with an editable input file. The Apple figures come from its historical 10-K. The order book and CSV use fixed inputs for calculation, independent of market feeds. The collection has no live quote feed or broker connection and cannot place orders. Check [methods and sources](SOURCES.md) before relying on any output.

</details>

<details>
<summary><strong>What leaves my computer?</strong></summary>

The Python calculators read local data and print JSON. If you use a hosted agent, your provider may receive prompts and files. Its access, costs and tool policies apply. Keep account identifiers, credentials and wallet secrets out of inputs and public issues.

</details>

<details>
<summary><strong>Do backtests include all costs?</strong></summary>

The CSV example applies the supplied fee to each fill and assumes exact fills at modeled prices. Spreads, slippage, taxes and market impact can change the outcome. These calculations depend on your assumptions and do not constitute investment advice.

</details>

## Verify and contribute

```sh
python -m unittest discover -s tests -q
python tests/isolated.py
```

The first suite checks known answers, changed inputs, invalid data and financial identities. The second installs each skill into two temporary project layouts and runs all **200 checks** in isolated Python processes without calling a model.

[Contributing guide](CONTRIBUTING.md) · [Report a calculation error](https://github.com/nekt0/wall-street-skills/issues/new?template=calculation-error.yml) · [Propose a skill](https://github.com/nekt0/wall-street-skills/issues/new?template=skill-request.yml) · [Rebuild the graphics](docs/artwork/README.md)

## Contributors & tools

<a href="https://github.com/nekt0"><img src="https://avatars.githubusercontent.com/u/103429302?s=128" width="64" alt="Nekt0"></a>

**[Nekt0](https://github.com/nekt0)** · Author and maintainer of Wall Street Skills

[Claude Code](#install-for-claude-code) runs project skills from `.claude/skills/`. [Codex](#install-for-codex) runs them from `.agents/skills/` and assisted with development and testing.

<a href="https://x.com/Nekt_0"><img src="assets/follow.png" width="134" alt="Follow @Nekt_0 on X"></a> &nbsp; [Get started ↑](#get-started)
