# -*- mode: python ; coding: utf-8 -*-
import os

a = Analysis(
    ["app.py"],
    pathex=[],
    binaries=[("third_party/libredwg/dwg2dxf.exe", "libredwg")],
    datas=[
        ("esempio.dwg", "."),
        ("LICENSE-libredwg.txt", "."),
        ("LICENSE-libiconv.txt", "."),
        ("THIRD_PARTY_NOTICES.md", "."),
    ],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)

# PyInstaller mette le DLL del convertitore nella radice: servono accanto a dwg2dxf.exe.
seen = set()
binaries = []
for dest, src, typ in a.binaries:
    if dest.lower() in ("libredwg-0.dll", "libiconv-2.dll"):
        dest = os.path.join("libredwg", os.path.basename(dest))
    if dest in seen:
        continue
    seen.add(dest)
    binaries.append((dest, src, typ))
a.binaries = binaries

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="DWG-DXF-Studio",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
