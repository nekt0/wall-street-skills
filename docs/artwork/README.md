# Rebuild the artwork

[Return to Wall Street Skills](../../README.md) · [Social preview](../../assets/social.png)

The checked-in graphics work as ordinary files. The following steps are for contributors who want to regenerate them. The 100 calculators and the installer use only Python's standard library.

Run from the repository root. Use a separate Python 3.12 virtual environment for rendering. The font step needs an internet connection only on its first run.

```sh
python -m venv .venv
```

Activate with `source .venv/bin/activate` on macOS or Linux. In Windows PowerShell use `.\.venv\Scripts\Activate.ps1`. Then run

```sh
python -m pip install Pillow==13.0.0
python docs/artwork/fonts.py
python docs/artwork/cover.py
python docs/artwork/nav.py
python docs/artwork/order_flow.py
python docs/artwork/figures.py
```

The font helper pins a [Google Fonts revision](https://github.com/google/fonts/tree/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl), verifies each file's SHA-256 and caches fonts under `~/.cache/wss-fonts`. Set `WSS_FONTS` to override that directory. Fonts used under the SIL Open Font License include [DM Serif Display](https://github.com/google/fonts/blob/main/ofl/dmserifdisplay/OFL.txt), [DM Sans](https://github.com/google/fonts/blob/main/ofl/dmsans/OFL.txt) and [IBM Plex Mono](https://github.com/google/fonts/blob/main/ofl/ibmplexmono/OFL.txt). No fonts load in the reader's browser.

| File | Source |
| --- | --- |
| `cover.py` | Procedural waterfront, rosette and the 12 closing prices in [prices.csv](../../examples/prices.csv). The mark at 116 is the last close. The same drawing primitives produce the 1280 × 640 social card. |
| `nav.py` | Six image links at three times display resolution. |
| `order_flow.py` | Two layouts of the [book sweep](../../skills/book-sweep/SKILL.md). The interpolation illustrates consumption of each level. Elapsed time is illustrative. |
| `figures.py` | The filing, valuation, portfolio and backtest figures call the CLI. The flow diagram shows two access paths. |

Inspect regenerated files in [assets](../../assets) at desktop and phone widths. Review labels against the JSON if an input changes. Upload the social preview separately in the repository settings after regenerating it.
