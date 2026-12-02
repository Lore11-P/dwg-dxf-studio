# Third-party notices

The app uses the separate programs below. They are not part of the app and are governed by
their own licenses. The app invokes `dwg2dxf.exe` as a separate process; it does not link
against or load LibreDWG in-process.

## GNU LibreDWG 0.15

- Files: `third_party/libredwg/dwg2dxf.exe`, `third_party/libredwg/libredwg-0.dll`
- License: **GPL-3.0-or-later**. Full text:
  [`third_party/licenses/GPL-3.0-or-later.txt`](third_party/licenses/GPL-3.0-or-later.txt)
- Project: <https://www.gnu.org/software/libredwg/>
- Exact version/source: <https://github.com/LibreDWG/libredwg/releases/tag/0.15>
  (source tarball: <https://ftp.gnu.org/gnu/libredwg/libredwg-0.15.tar.xz>)
- Windows build used: `libredwg-0.15-win64.zip`, SHA-256
  `d1470a554df855d6adc6423e6e6dc564ff1ac64506d552c34816ce6b454e23da`
- Shipped file SHA-256:
  - `dwg2dxf.exe`: `0d6dcd09bbc2c9639fece144f0f50e017c95d0b188aab54f410a3a73d6ba8c6`
  - `libredwg-0.dll`: `2d88ce61663c0d3a88a5a9c05a068171c3e19c88a8b3fa5c9107c327a1d19dc9`
- Modifications: none
- Source availability: the exact Corresponding Source is available at the links above for as
  long as the binaries are distributed.

## GNU libiconv (libiconv-2.dll)

- File: `third_party/libredwg/libiconv-2.dll`
- License: **LGPL-2.1-or-later**. Full text:
  [`third_party/licenses/LGPL-2.1-or-later.txt`](third_party/licenses/LGPL-2.1-or-later.txt)
- Project: <https://www.gnu.org/software/libiconv/>
- Source: <https://ftp.gnu.org/gnu/libiconv/> (version as bundled in the LibreDWG 0.15 win64 build)
- Shipped file SHA-256:
  `ff31fa811f9c07cc7fdaa68c9e8bca3a7b4fdf6e0a079a58175ea58ba139c7ae`
- Modifications: none

## Source offer

The complete Corresponding Source for the GPL/LGPL components is available at the URLs above
for as long as the binaries are distributed. Source archives and checksums are also linked from
the GitHub release page.
