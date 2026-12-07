# Clean-install log — v1.5.1 (Cycle 006)

Log aktual, dijalankan 2026-12-07 dari artefak wheel rilis (bukan
sekadar ganti teks dari log v1.3.0 lama).

- Commit dasar (remote head sebelum Cycle 006):
  `6df6ffd0079add754b3c5789082abe0b4acff2fb`
  ("Cycle 005 v1.5.0"). Commit final Cycle 006 diterbitkan di laporan
  rilis eksternal (commit tidak dapat memuat hash-nya sendiri).
- Python `3.12.3`, pip `24.0` (venv baru), platform Linux x86_64.

## Perintah lengkap

```bash
SOURCE_DATE_EPOCH=1765152000 python3 -m pip wheel . --no-deps -w /tmp/cycle006/dist
sha256sum /tmp/cycle006/dist/aether_prompt_optimizer-1.5.1-py3-none-any.whl
python3 -m venv /tmp/cycle006/venv
/tmp/cycle006/venv/bin/python --version
/tmp/cycle006/venv/bin/pip --version
/tmp/cycle006/venv/bin/pip install /tmp/cycle006/dist/aether_prompt_optimizer-1.5.1-py3-none-any.whl
cd /tmp && /tmp/cycle006/venv/bin/python -c "import aether_prompt_optimizer as a; print(a.__version__, a.parse_prompt('Ringkas').segments[0].trust, a.__file__)"
/tmp/cycle006/venv/bin/aether-prompt lint --text "Ringkas laporan dengan format tabel"
# checkout bersih (salinan repo tanpa build/egg-info/__pycache__):
python3 -m unittest discover tests
python3 scripts/verify_release.py --check
```

## Output terverifikasi

```text
Created wheel for aether-prompt-optimizer: filename=aether_prompt_optimizer-1.5.1-py3-none-any.whl size=91261 sha256=b9aa4d2676f423c4c158a24b76b78d4f8e3b7e3c9853f595463b3e2ca94e8d18
b9aa4d2676f423c4c158a24b76b78d4f8e3c9853f595463b3e2ca94e8d18  aether_prompt_optimizer-1.5.1-py3-none-any.whl
Python 3.12.3
pip 24.0 from /tmp/cycle006/venv/lib/python3.12/site-packages/pip (python 3.12)
Successfully installed aether-prompt-optimizer-1.5.1
1.5.1 untrusted /tmp/cycle006/venv/lib/python3.12/site-packages/aether_prompt_optimizer/__init__.py
Skor kualitas: 78.4/100  (token~8, kata=5)
CLI exit 0
```

Hash berkas terpasang (site-packages venv):

```text
bc5b60cec619ef9880c593ba4627a791a783f2b867357a10cf597bee056b6cec  aether_prompt_optimizer/__init__.py
e4a00724dea1b715f8d5e160d77a47bad36140d0cb629d3b9f4feeb9a4bdc52e  aether_prompt_optimizer/security.py
fd698d1beb132fe405f56b501244ec9342f45d0731ea067c071ed36848143803  aether_prompt_optimizer/cli.py
6200f9c45fd9401fd97afffe43b2b24188a0b15ad7c870cd0b3d15a8150310fb  aether_prompt_optimizer-1.5.1.dist-info/RECORD
```

Checkout bersih: `python3 -m unittest discover tests` -> **180 tests
OK**; `python3 scripts/verify_release.py --check` -> `VERIFIKASI OK`
(manifest memuat berkas ini; hash manifest final diterbitkan di
laporan rilis eksternal sebagai trust anchor, manifest tidak
self-hash dan tidak bertanda tangan).

Batas klaim: security-aware/constrained; security assurance **HOLD**,
Level 2 **BLOCKED** tanpa model nyata.
