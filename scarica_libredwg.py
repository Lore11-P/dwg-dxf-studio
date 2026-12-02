"""Scarica LibreDWG 0.15 (Windows 64 bit) per aprire i DWG senza ODA.

Eseguito da installa.bat; salva solo i file necessari in third_party/libredwg.
"""

from __future__ import annotations

import hashlib
import io
import urllib.request
import zipfile
from pathlib import Path

URL = "https://github.com/LibreDWG/libredwg/releases/download/0.15/libredwg-0.15-win64.zip"
SHA256 = "d1470a554df855d6adc6423e6e6dc564ff1ac64506d552c34816ce6b454e23da"
FILES = (
    "dwg2dxf.exe",
    "libredwg-0.dll",
    "libiconv-2.dll",
)
DEST = Path(__file__).resolve().parent / "third_party" / "libredwg"


def main() -> int:
    if all((DEST / name).is_file() for name in FILES):
        print("LibreDWG già presente.")
        return 0
    print("Scarico LibreDWG 0.15 (13 MB, una volta sola)...")
    req = urllib.request.Request(URL, headers={"User-Agent": "dwg-dxf-studio"})
    with urllib.request.urlopen(req, timeout=180) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != SHA256:
        print("Checksum non valido: download interrotto.")
        return 1
    DEST.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for name in FILES:
            with archive.open(name) as src, open(DEST / name, "wb") as dst:
                dst.write(src.read())
    print(f"LibreDWG installato in {DEST}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
