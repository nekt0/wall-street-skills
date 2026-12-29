"""Local command line for Wall Street Skills. Python 3.10+ standard library."""

import argparse
import csv
from datetime import datetime, timezone
import json
import math
from pathlib import Path
import re
import runpy
import shutil
import sys


ROOT = Path(__file__).resolve().parent
CATALOG = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
GROUPS = ["quant", "trading", "financial", "banking", "risk", "portfolio", "crypto", "market"]
FILES = ("SKILL.md", "scripts/run.py", "examples/input.json")


def check(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    obj = {}
    for key, value in pairs:
        check(key not in obj, f"Duplicate field {key!r}")
        obj[key] = value
    return obj


def bad_constant(token):
    raise ValueError(f"Invalid JSON number {token}")


def load(path):
    raw = sys.stdin.buffer.read() if path == "-" else Path(path).read_bytes()
    return json.loads(
        raw.decode("utf-8-sig"), object_pairs_hook=unique, parse_constant=bad_constant
    )


def output(obj):
    print(json.dumps(obj, indent=2, allow_nan=False))


def folder(name):
    check(
        isinstance(name, str) and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) and name in CATALOG,
        f"Unknown skill {name!r}. Run python wss.py list",
    )
    return ROOT / "skills" / name


def calculator(name):
    # Only allow catalogued local modules. Data cannot specify a file to execute.
    return runpy.run_path(str(folder(name) / "scripts" / "run.py"))["evaluate"]


def demo(name):
    data = load(folder(name) / "examples" / "input.json")
    return {"skill": name, "example": True, "inputs": data, "result": calculator(name)(data)}


def batch(plan):
    check(isinstance(plan, list) and 1 <= len(plan) <= 500, "Supply an array of 1–500 jobs")
    results = []
    for index, job in enumerate(plan, 1):
        check(
            isinstance(job, dict) and set(job) == {"skill", "input"},
            f"Job {index} requires skill and input",
        )
        name = job["skill"]
        try:
            result = calculator(name)(job["input"])
        except (ValueError, TypeError, LookupError, ArithmeticError) as exc:
            raise ValueError(f"Job {index} ({name}): {exc}") from exc
        results.append({"skill": name, "result": result})
    return results


def plain_json(path):
    return Path(path).read_text(encoding="utf-8").strip()


def price_report(file, window, annual, fee_bps):
    """A price history workflow. Dates can skip non-trading days."""
    stamps, opens, closes = [], [], []
    with Path(file).open(encoding="utf-8-sig", newline="") as source:
        rows = csv.reader(source, strict=True)
        fields = [v.strip().lower() for v in next(rows, [])]
        check(
            len(fields) == len(set(fields)) and {"timestamp", "open", "close"} <= set(fields),
            "Use unique CSV headers including timestamp, open and close",
        )
        for row in rows:
            if not row:
                continue
            check(len(row) == len(fields), f"Wrong number of fields on line {rows.line_num}")
            record = dict(zip(fields, row))
            stamp = record["timestamp"].strip()
            moment = datetime.fromisoformat(
                stamp.removesuffix("Z") + ("+00:00" if stamp.endswith("Z") else "")
            )
            check(
                len(stamp) == 10 or moment.tzinfo is not None,
                "Times must include Z or a UTC offset",
            )
            moment = (
                moment.replace(tzinfo=timezone.utc)
                if len(stamp) == 10
                else moment.astimezone(timezone.utc)
            )
            check(
                not stamps or moment > stamps[-1],
                f"Timestamps out of order on line {rows.line_num}",
            )
            stamps.append(moment)
            op, cl = float(record["open"]), float(record["close"])
            check(
                all(math.isfinite(p) and p > 0 for p in (op, cl)),
                f"Bad open or close on line {rows.line_num}",
            )
            opens.append(op)
            closes.append(cl)
    check(2 <= window < len(stamps), "Provide at least window + 1 bars and window >= 2")
    returns = [b / a - 1 for a, b in zip(closes, closes[1:])]
    trend = calculator("moving-average-backtest")(
        dict(opens=opens, closes=closes, window=window, fee_bps=fee_bps)
    )
    draw = calculator("max-drawdown")({"equity": closes})
    vol = calculator("rolling-volatility")(
        dict(returns=returns, window=window, periods_per_year=annual)
    )
    session = calculator("session-attribution")(
        dict(previous_close=closes[0], opens=opens[1:], closes=closes[1:])
    )
    for field in ("peak", "trough", "recovered"):
        index = draw[field + "_index"]
        draw[field + "_utc"] = stamps[index].isoformat() if index is not None else None
    return {
        "sample": {
            "from_utc": stamps[0].isoformat(),
            "to_utc": stamps[-1].isoformat(),
            "bars": len(stamps),
            "window": window,
            "periods_per_year": annual,
            "fee_bps_per_side": fee_bps,
            "trend_start_utc": stamps[window].isoformat(),
        },
        "underlying_drawdown": draw,
        "underlying_volatility": {k: v for k, v in vol.items() if k != "annualized"},
        "underlying_session_attribution": session,
        "trend_backtest": trend,
    }


def install(client, project, names, dry_run):
    """Install only into an explicit project. Preflight every destination before copying."""
    project = Path(project).expanduser().resolve(strict=True)
    check(project.is_dir(), "Project must be an existing directory")
    target = project / (".agents" if client == "codex" else ".claude") / "skills"
    for part in (target.parent, target):
        check(not part.is_symlink() and part.resolve() == part, f"Refusing a linked target {part}")
        check(not part.exists() or part.is_dir(), f"Not a directory: {part}")
    pending = []
    skipped = []
    for name in sorted(set(names)):
        src, dest = folder(name), target / name
        for rel in FILES:
            source = src / rel
            check(
                source.is_file() and source.resolve() == source,
                f"Missing or linked source {source}",
            )
        check(not dest.is_symlink() and dest.resolve() == dest, f"Refusing a linked target {dest}")
        if dest.exists():
            # Unknown files can change a skill's behavior. Only accept identical installations.
            check(dest.is_dir(), f"Destination exists: {dest}")
            extras = [
                p
                for p in dest.rglob("*")
                if p.is_symlink()
                or p.resolve() != p
                or p.relative_to(dest).as_posix() not in (*FILES, "examples", "scripts")
            ]
            same = not extras and all(
                (dest / f).is_file() and (src / f).read_bytes() == (dest / f).read_bytes()
                for f in FILES
            )
            check(same, f"Conflict at {dest}. No existing skill will be overwritten.")
            skipped.append(name)
        else:
            pending.append((src, dest))
    if dry_run:
        print("Preview only. No files changed.")
    for src, dest in pending:
        if not dry_run:
            dest.mkdir(parents=True, exist_ok=False)
            for f in FILES:
                (dest / f).parent.mkdir(exist_ok=True)
                # Never overwrite a pre-existing file, including on a concurrent install.
                with (src / f).open("rb") as source, (dest / f).open("xb") as out:
                    shutil.copyfileobj(source, out)
        print(("Would add " if dry_run else "Added ") + str(dest))
    print(f"{len(pending)} new, {len(skipped)} already identical. Target: {target}")


def main():
    parser = argparse.ArgumentParser(
        description="Run or install individual finance skills locally."
    )
    commands = parser.add_subparsers(dest="command", required=True)
    listing = commands.add_parser("list", help="Browse the catalog or search by keyword")
    listing.add_argument("query", nargs="?", default="")
    listing.add_argument("--category", choices=GROUPS)
    for command, help_text in [
        ("show", "Read instructions and the example input"),
        ("demo", "Run the skill's labeled example"),
        ("run", "Run a skill on local JSON"),
    ]:
        sub = commands.add_parser(command, help=help_text)
        sub.add_argument("skill")
        if command == "run":
            sub.add_argument("file", help="Path to a JSON object, or - for stdin")
    commands.add_parser("batch", help="Run a JSON array of analysis jobs").add_argument("file")
    price = commands.add_parser("prices", help="Run four skills on one timestamp,open,close CSV")
    price.add_argument("file")
    price.add_argument("--window", type=int, required=True)
    price.add_argument("--periods-per-year", type=int, required=True)
    price.add_argument("--fee-bps", type=float, required=True)
    inst = commands.add_parser(
        "install", help="Copy a selection into a project without overwriting"
    )
    inst.add_argument("client", choices=("codex", "claude"))
    inst.add_argument("skills", nargs="*", help="One or more skill names")
    inst.add_argument("--project", required=True, help="An existing project directory")
    inst.add_argument("--category", choices=GROUPS)
    inst.add_argument("--all", action="store_true", help="Select all 100 skills")
    inst.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        if args.command == "list":
            for group in GROUPS:
                if args.category and args.category != group:
                    continue
                for name, info in sorted(CATALOG.items()):
                    if (
                        group == info["category"]
                        and args.query.lower() in (name + " " + " ".join(info.values())).lower()
                    ):
                        print(f"{group:10} {name:30} {info['title']}")
        elif args.command == "show":
            directory = folder(args.skill)
            print(plain_json(directory / "SKILL.md") + "\n\n## Example input\n")
            print(plain_json(directory / "examples" / "input.json"))
        elif args.command == "run":
            output(calculator(args.skill)(load(args.file)))
        elif args.command == "demo":
            output(demo(args.skill))
        elif args.command == "batch":
            output(batch(load(args.file)))
        elif args.command == "prices":
            output(price_report(args.file, args.window, args.periods_per_year, args.fee_bps))
        elif args.command == "install":
            check(
                sum(map(bool, (args.skills, args.category, args.all))) == 1,
                "Specify skill names, --category, or --all",
            )
            names = args.skills or [
                k for k, v in CATALOG.items() if args.all or v["category"] == args.category
            ]
            install(args.client, args.project, names, args.dry_run)
    except (
        ValueError,
        TypeError,
        OSError,
        LookupError,
        ArithmeticError,
        RecursionError,
        csv.Error,
    ) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    if sys.version_info < (3, 10):
        raise SystemExit("Use Python 3.10 or newer.")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
