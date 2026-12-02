"""Conversione DWG -> DXF con LibreDWG incluso nell'app.

Nessuna installazione esterna: `dwg2dxf.exe` e le sue DLL stanno in
`libredwg/` accanto all'exe (o in `third_party/libredwg/` da sorgente).
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CREATE_NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)
FILES = ("dwg2dxf.exe", "libredwg-0.dll", "libiconv-2.dll")


def bin_dir() -> Path:
    """Cartella dei binari LibreDWG, dentro il bundle PyInstaller o nel repo."""
    if getattr(sys, "frozen", False):
        base = Path(getattr(sys, "_MEIPASS", Path(sys.executable).parent))
        return base / "libredwg"
    return Path(__file__).resolve().parent / "third_party" / "libredwg"


def converter() -> Path | None:
    exe = bin_dir() / "dwg2dxf.exe"
    return exe if exe.is_file() else None


def available() -> bool:
    return all((bin_dir() / name).is_file() for name in FILES)


def _stage_dir() -> tempfile.TemporaryDirectory:
    """Cartella temporanea con percorso ASCII: LibreDWG non legge nomi Unicode."""
    bases = []
    programdata = os.environ.get("ProgramData")
    if programdata:
        bases.append(Path(programdata) / "dwg-dxf-studio")
    bases.append(None)
    for base in bases:
        try:
            if base is not None:
                base.mkdir(parents=True, exist_ok=True)
            return tempfile.TemporaryDirectory(prefix="dwg2dxf_", dir=base)
        except OSError:
            continue
    return tempfile.TemporaryDirectory(prefix="dwg2dxf_")


def dwg_to_dxf(src: Path, dst: Path) -> Path:
    """Converte un DWG in DXF; solleva RuntimeError con il messaggio di LibreDWG."""
    exe = converter()
    if exe is None:
        raise RuntimeError(
            "Convertitore DWG (LibreDWG) non trovato.\n"
            "Reinstalla l'app oppure salva/apri il file come DXF."
        )
    src, dst = Path(src), Path(dst)
    dst.parent.mkdir(parents=True, exist_ok=True)
    with _stage_dir() as tmp:
        stage = Path(tmp)
        # percorsi ASCII: il main() ANSI di LibreDWG tronca i nomi non cp1252
        staged_in = stage / "in.dwg"
        staged_out = stage / "out.dxf"
        shutil.copyfile(src, staged_in)
        proc = subprocess.run(
            [str(exe), "-y", "-v0", "-o", str(staged_out), str(staged_in)],
            capture_output=True,
            text=True,
            errors="replace",
            creationflags=CREATE_NO_WINDOW,
            timeout=300,
        )
        ok = proc.returncode == 0 and staged_out.is_file() and staged_out.stat().st_size > 0
        if ok:
            with open(staged_out, "rb") as fh:
                fh.seek(max(0, staged_out.stat().st_size - 64))
                ok = b"EOF" in fh.read()
        if not ok:
            detail = (proc.stderr or proc.stdout or "").strip()
            if detail:
                detail = detail[-800:]
            raise RuntimeError(
                f"Conversione DWG non riuscita (codice {proc.returncode})."
                + (f"\n\n{detail}" if detail else "")
            )
        shutil.copyfile(staged_out, dst)
    return dst
