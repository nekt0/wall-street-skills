"""Optional artwork preparation. Fetch only pinned OFL font files into the user cache."""

import hashlib
import os
from pathlib import Path
from urllib.request import urlopen

FONTS = Path(os.environ.get("WSS_FONTS", Path.home() / ".cache" / "wss-fonts"))
REVISION = "d50d12f162efc7bde4ce60f64b03949c56c9f317"
SOURCES = {
    "dmserifdisplay/DMSerifDisplay-Regular.ttf": "8cc3643535edf039aa5d95440a8542735e9197e4f4b8d9303e980fefbf5ab616",
    "dmserifdisplay/DMSerifDisplay-Italic.ttf": "df74c0ac387baeaeb0fe4f2324e1668e6a3ed8c09cd9796fe162c71753e19e45",
    "dmsans/DMSans[opsz,wght].ttf": "8cd08d97e89c24d0aa92edd2f0f4c8ee6195eee9b7c9f154865a58b02f0c1c0d",
    "ibmplexmono/IBMPlexMono-Medium.ttf": "a9b4c49bb299e05b5f6c481e7fb5e78943d2793249a0c8874ab574a2d1ea6755",
}


if __name__ == "__main__":
    FONTS.mkdir(exist_ok=True, parents=True)
    for remote, checksum in SOURCES.items():
        path = FONTS / Path(remote).name
        if path.exists():
            data = path.read_bytes()
        else:
            escaped = remote.replace("[", "%5B").replace("]", "%5D")
            with urlopen(
                f"https://raw.githubusercontent.com/google/fonts/{REVISION}/ofl/{escaped}",
                timeout=20,
            ) as source:
                data = source.read()
        if hashlib.sha256(data).hexdigest() != checksum:
            raise ValueError(f"Unexpected contents for {path.name}")
        if not path.exists():
            with path.open("xb") as target:
                target.write(data)
        print(f"Verified {path.name}")
