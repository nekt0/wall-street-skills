"""Exercise every copied script in a separate Python process with site packages disabled."""

from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
import io
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import wss  # noqa: E402  (local checkout, also when launched from tests/)


def run_one(job):
    folder, expected = job
    result = subprocess.run(
        [sys.executable, "-I", "-S", "scripts/run.py", "examples/input.json"],
        cwd=folder,
        capture_output=True,
        timeout=40,
        encoding="utf-8",
    )
    if result.returncode or json.loads(result.stdout) != expected:
        raise RuntimeError(f"Unexpected output at {folder}\n{result.stderr}")


def main():
    with TemporaryDirectory() as temp:
        root = Path(temp)
        expected = {name: wss.demo(name)["result"] for name in wss.CATALOG}
        jobs = []
        for client, subpath in [("codex", ".agents"), ("claude", ".claude")]:
            with redirect_stdout(io.StringIO()):
                wss.install(client, root, wss.CATALOG, False)
                wss.install(client, root, wss.CATALOG, False)
            for name in wss.CATALOG:
                dst = root / subpath / "skills" / name
                for f in wss.FILES:
                    if (dst / f).read_bytes() != (wss.folder(name) / f).read_bytes():
                        raise RuntimeError(f"Mismatch in {name}/{f}")
                jobs.append((dst, expected[name]))
        with ThreadPoolExecutor(max_workers=6) as pool:
            list(pool.map(run_one, jobs))
        print(
            f"{len(jobs)} isolated CLI examples passed in temporary Codex and Claude Code project folders."
        )


if __name__ == "__main__":
    main()
