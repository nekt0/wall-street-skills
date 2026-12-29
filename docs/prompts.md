[← Wall Street Skills](../README.md) · [Skill catalog](../CATALOG.md)

# Eight questions to ask your agent

Each prompt starts with the JSON file in its skill folder. Pick your client, paste one block into a new project session, then expand the answer to check the math.

| Question | Skill |
| :--- | :--- |
| [Can a release timestamp leak into a backtest?](#quant-research) | `point-in-time-join` |
| [Can a daily bar tell us which exit fired first?](#trading) | `bracket-replay` |
| [Did higher earnings explain the entire EPS gain?](#financial-analysis) | `eps-bridge` |
| [What happens if the buyer captures no synergies?](#investment-banking) | `merger-accretion` |
| [How can a tail include half an observation?](#risk-management) | `expected-shortfall` |
| [Which part of the active return came from stock selection?](#portfolio-management) | `performance-attribution` |
| [Why did a long and a short both receive funding?](#crypto-research) | `crypto-funding` |
| [What could the analyst have known before the amendment?](#market-intelligence) | `sec-facts` |

## Before you paste

From the repository root, choose **one** command. Replace `../my-project` with an existing project directory and `point-in-time-join` with the skill ID from the table. To try every example, replace the ID with `--all`.

**Claude Code** · installs into `.claude/skills/`

```sh
python wss.py install claude point-in-time-join --project ../my-project
```

**Codex** · installs into `.agents/skills/`

```sh
python wss.py install codex point-in-time-join --project ../my-project
```

Open the destination project in your client. Use Python 3.10 or later and allow the local script to run. Paths in the prompts are relative to the installed skill folder. The calculations need no API keys. Your agent may send prompts and files to its provider.

**Python only** · Run `python wss.py run point-in-time-join skills/point-in-time-join/examples/input.json` in this checkout to see the unmodified case. On Windows, you can use `py -3` in place of `python`.

## Quant Research

**Can a release timestamp leak into a backtest?**

[point-in-time-join](../skills/point-in-time-join/SKILL.md) · [Input JSON](../skills/point-in-time-join/examples/input.json) · [More in this section](../CATALOG.md#quant-research)

**Claude Code**

```text
/point-in-time-join Run scripts/run.py on examples/input.json.
For every decision, show the source time, value and status.
Why is time 5 different from time 6? Rerun with max_age set to 4 via stdin.
Keep the example file intact. Identify the one value that changes.
```

**Codex**

```text
Use $point-in-time-join to run scripts/run.py on examples/input.json.
For every decision, show the source time, value and status.
Why is time 5 different from time 6? Rerun with max_age set to 4 via stdin.
Keep the example file intact. Identify the one value that changes.
```

<details>
<summary>Check the calculation</summary>

At time **5**, the release stamped 5 is still ineligible. The previous reading is four units old, past the default limit of three. Raising the limit to four admits **40** at time 5. The newer reading **48** first appears at the decision at time 6.

</details>

[↑ Questions](#eight-questions-to-ask-your-agent) · [Setup](#before-you-paste)

## Trading

**Can a daily bar tell us which exit fired first?**

[bracket-replay](../skills/bracket-replay/SKILL.md) · [Input JSON](../skills/bracket-replay/examples/input.json) · [More in this section](../CATALOG.md#trading)

**Claude Code**

```text
/bracket-replay Run scripts/run.py on examples/input.json.
Find the first bar that touches a stop or target. Check its open first.
Give every possible exit price and return consistent with the bar.
Say what extra data would settle the order of events.
```

**Codex**

```text
Use $bracket-replay to run scripts/run.py on examples/input.json.
Find the first bar that touches a stop or target. Check its open first.
Give every possible exit price and return consistent with the bar.
Say what extra data would settle the order of events.
```

<details>
<summary>Check the calculation</summary>

Bar **2** opens at 103, then spans both 95 and 110. Either **−5%** or **+10%** is possible under the exact-fill assumption. The daily high and low alone cannot establish which came first.

</details>

[↑ Questions](#eight-questions-to-ask-your-agent) · [Setup](#before-you-paste)

## Financial Analysis

**Did higher earnings explain the entire EPS gain?**

[eps-bridge](../skills/eps-bridge/SKILL.md) · [Input JSON](../skills/eps-bridge/examples/input.json) · [More in this section](../CATALOG.md#financial-analysis)

**Claude Code**

```text
/eps-bridge Run scripts/run.py on examples/input.json.
Explain the EPS change. Vary income first, then share count.
Report both effects per share and as percentages of the gain.
Explain what evidence would be needed to attribute the change to buybacks.
```

**Codex**

```text
Use $eps-bridge to run scripts/run.py on examples/input.json.
Explain the EPS change. Vary income first, then share count.
Report both effects per share and as percentages of the gain.
Explain what evidence would be needed to attribute the change to buybacks.
```

<details>
<summary>Check the calculation</summary>

Basic EPS rises from **2.00 to 2.40**. Higher earnings add **0.16** (40%) and fewer weighted shares add **0.24** (60%). The sample contains no share roll-forward to distinguish repurchases from other changes.

</details>

[↑ Questions](#eight-questions-to-ask-your-agent) · [Setup](#before-you-paste)

## Investment Banking

**What happens if the buyer captures no synergies?**

[merger-accretion](../skills/merger-accretion/SKILL.md) · [Input JSON](../skills/merger-accretion/examples/input.json) · [More in this section](../CATALOG.md#investment-banking)

**Claude Code**

```text
/merger-accretion Run scripts/run.py on examples/input.json.
Compare standalone EPS with the base deal. Then set synergies to 0 and rerun
via stdin, preserving the file. Give accretion or dilution for both deals
and the annual pretax synergies required to keep EPS flat.
```

**Codex**

```text
Use $merger-accretion to run scripts/run.py on examples/input.json.
Compare standalone EPS with the base deal. Then set synergies to 0 and rerun
via stdin, preserving the file. Give accretion or dilution for both deals
and the annual pretax synergies required to keep EPS flat.
```

<details>
<summary>Check the calculation</summary>

Standalone EPS is **2.00**. The deal raises EPS to **2.09** (+4.55%) in the base case and cuts it to **1.93** (−3.64%) with zero synergies. EPS stays flat when annual pretax synergies reach **5.33** in the same units as income. Percentages use unrounded EPS.

</details>

[↑ Questions](#eight-questions-to-ask-your-agent) · [Setup](#before-you-paste)

## Risk Management

**How can a tail include half an observation?**

[expected-shortfall](../skills/expected-shortfall/SKILL.md) · [Input JSON](../skills/expected-shortfall/examples/input.json) · [More in this section](../CATALOG.md#risk-management)

**Claude Code**

```text
/expected-shortfall Run scripts/run.py on examples/input.json.
Show the effective number of tail observations at the sample confidence.
Write out the weighted loss calculation. Rerun via stdin at confidence 0.8,
leaving the source unchanged. Why does the answer move?
```

**Codex**

```text
Use $expected-shortfall to run scripts/run.py on examples/input.json.
Show the effective number of tail observations at the sample confidence.
Write out the weighted loss calculation. Rerun via stdin at confidence 0.8,
leaving the source unchanged. Why does the answer move?
```

<details>
<summary>Check the calculation</summary>

At 70% confidence, the tail contains 1.5 observations. The mean loss is **800**, from (1,000 + 0.5 × 400) ÷ 1.5. At 80%, only the worst loss of **1,000** remains.

</details>

[↑ Questions](#eight-questions-to-ask-your-agent) · [Setup](#before-you-paste)

## Portfolio Management

**Which part of the active return came from stock selection?**

[performance-attribution](../skills/performance-attribution/SKILL.md) · [Input JSON](../skills/performance-attribution/examples/input.json) · [More in this section](../CATALOG.md#portfolio-management)

**Claude Code**

```text
/performance-attribution Run scripts/run.py on examples/input.json.
Label the sectors A and B in input order. Build a table with allocation,
selection and interaction in basis points by sector, including a total.
Reconcile that total to portfolio return minus benchmark return.
```

**Codex**

```text
Use $performance-attribution to run scripts/run.py on examples/input.json.
Label the sectors A and B in input order. Build a table with allocation,
selection and interaction in basis points by sector, including a total.
Reconcile that total to portfolio return minus benchmark return.
```

<details>
<summary>Check the calculation</summary>

The portfolio earns **8.8%** and the benchmark **7.5%**. Allocation adds **50 bp**, selection adds **50 bp** and interaction adds **30 bp**. The selection effect splits into +100 bp for A and −50 bp for B.

</details>

[↑ Questions](#eight-questions-to-ask-your-agent) · [Setup](#before-you-paste)

## Crypto Research

**Why did a long and a short both receive funding?**

[crypto-funding](../skills/crypto-funding/SKILL.md) · [Input JSON](../skills/crypto-funding/examples/input.json) · [More in this section](../CATALOG.md#crypto-research)

**Claude Code**

```text
/crypto-funding Run scripts/run.py on examples/input.json.
Make a settlement ledger with signed position, mark, rate and transfer.
Explain the sign of each transfer. Reconcile total funding, trade P&L
and fees to the final P&L in quote currency.
```

**Codex**

```text
Use $crypto-funding to run scripts/run.py on examples/input.json.
Make a settlement ledger with signed position, mark, rate and transfer.
Explain the sign of each transfer. Reconcile total funding, trade P&L
and fees to the final P&L in quote currency.
```

<details>
<summary>Check the calculation</summary>

The account pays **0.20**, then receives **0.42** on a long at a negative rate and **0.30** on a short at a positive rate. Net funding is **+0.52**. Adding trading P&L of 4 and deducting fees of 0.50 leaves **4.02**.

</details>

[↑ Questions](#eight-questions-to-ask-your-agent) · [Setup](#before-you-paste)

## Market Intelligence

**What could the analyst have known before the amendment?**

[sec-facts](../skills/sec-facts/SKILL.md) · [Input JSON](../skills/sec-facts/examples/input.json) · [More in this section](../CATALOG.md#market-intelligence)

**Claude Code**

```text
/sec-facts Run scripts/run.py on examples/input.json.
Compare the sample cutoff with as_of 2025-04-01. Use stdin for the second
run and leave the file intact. Show the tag, period, unit, form, filing date
and value for each cutoff. Flag missing accession numbers. Stay offline.
```

**Codex**

```text
Use $sec-facts to run scripts/run.py on examples/input.json.
Compare the sample cutoff with as_of 2025-04-01. Use stdin for the second
run and leave the file intact. Show the tag, period, unit, form, filing date
and value for each cutoff. Flag missing accession numbers. Stay offline.
```

<details>
<summary>Check the calculation</summary>

On March 1, 2025, the latest eligible FY2024 Revenue observation is **800 USD** from the February 10 Form 10-K. The April 1 Form 10-K/A changes the value to **830 USD**. Both input rows omit accession numbers. Filing dates alone give no intraday timing.

</details>

[↑ Questions](#eight-questions-to-ask-your-agent) · [Setup](#before-you-paste)
