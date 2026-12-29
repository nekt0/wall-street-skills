# Contributing to Wall Street Skills

[Report a calculation error](https://github.com/nekt0/wall-street-skills/issues/new?template=calculation-error.yml) · [Propose a skill](https://github.com/nekt0/wall-street-skills/issues/new?template=skill-request.yml) · [Browse the catalog](CATALOG.md)

A useful contribution can be as small as a three-line example that exposes a rounding error. Use synthetic data in public reports and patches. Leave out account numbers, personal file paths, keys, wallet details and private statements.

## Check a result by hand

From the repository root with Python 3.10+, try the [order book example](skills/book-sweep/examples/input.json).

```sh
python wss.py demo book-sweep
python -I -S skills/book-sweep/scripts/run.py skills/book-sweep/examples/input.json
```

The first command shows the inputs and result. The second runs the copied-folder entry point with site packages disabled. Its output should match the first command’s `result`.

| Check | Independent calculation |
| --- | --- |
| Filled quantity | 40 at 99.00 plus 60 at 99.20 gives 100 units. The next ask of 99.50 exceeds the 99.25 limit. |
| Remaining quantity | 150 requested − 100 filled = 50 units |
| Average price | (40 × 99.00 + 60 × 99.20) / 100 = 99.12 |

For a fix, add a regression test that fails on the old code. Show the arithmetic behind the new expectation and mention any convention that changes the answer.

## Add a calculator

Check for overlap with `python wss.py list` first. Each installed skill travels as three files. For example, a proposed `cash-runway` skill would have this layout.

```text
skills/cash-runway/
├── SKILL.md
├── examples/input.json
└── scripts/run.py
```

1. **Define the question.** Give the folder a lowercase, hyphenated name. In [catalog.json](catalog.json), map that name to a `title`, a `description` and a `category` from `GROUPS` in [wss.py](wss.py). Add a [catalog](CATALOG.md) row linking to `skills/cash-runway/SKILL.md` and its sample JSON.
2. **Write the guide.** Follow [book-sweep](skills/book-sweep/SKILL.md). Start the front matter with `name` matching the folder and a JSON-quoted `description` matching the catalog. Link to `examples/input.json` and `scripts/run.py`. State units, signs, timing, assumptions, limits and what a missing or undefined result means. Link new methods to primary references in [SOURCES.md](SOURCES.md).
3. **Implement the calculation.** Start from [the standalone script](skills/book-sweep/scripts/run.py). Keep `evaluate(data)` deterministic and import-safe. Accept one UTF-8 JSON object from a file or `-` for stdin. Reject missing and extra fields, non-finite numbers and invalid values with a useful `ValueError`. Print only the JSON result on success. Use the Python standard library and local inputs. The installed script must run without the checkout or network.
4. **Give reviewers a small example.** For the proposed calculator, `{"cash": 120, "monthly_burn": 30}` would yield four months at a constant burn rate. Define what happens at zero burn before writing the implementation.

## Cover the contract

Add an entry under the same name in [tests/cases.json](tests/cases.json). Each entry drives three tests in [tests/test_skills.py](tests/test_skills.py).

| Field | What to supply |
| --- | --- |
| `expected` | A nonempty set of independently computed result fields, such as `{"months": 4}`. |
| `invalid` | A full input object with the same keys and one invalid value. The suite also checks missing and extra keys. |
| `variation` | A replacement that changes the result, such as `{"path": ["monthly_burn"], "value": 40}`. |

If the collection grows, update the exact total and affected category count in `Integration.test_files_and_catalog` together. Keep the checks that match folders, catalog entries and test cases. Update the CLI help, published counts and artwork affected by the change.

## Verify and submit

```sh
python -m unittest discover -s tests -q
python tests/isolated.py
```

The second command installs every skill twice in temporary Codex and Claude Code project folders. It checks the files, then compares each standalone run with its local demo. No agent account is needed.

Open a focused pull request against `main`. Include the command you ran, the result and any checks you skipped. For a documentation change, point to the corrected example or link.
