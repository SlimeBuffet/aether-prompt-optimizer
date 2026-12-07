# Verification evidence — v1.5.1 (Cycle 006)

Penutup terakhir Level 1 menurut ChatGPT atas v1.5.0: log
clean-install basi. Diperbaiki aktual, bukan ganti teks.

1. **Clean-install artefak rilis**: wheel
   `aether_prompt_optimizer-1.5.1-py3-none-any.whl` dibangun dari
   sumber v1.5.1 (`SOURCE_DATE_EPOCH=1765152000`), SHA-256
   `b9aa4d2676f423c4c158a24b76b78d4f8e3b7e3c9853f595463b3e2ca94e8d18`,
   dipasang di venv baru (Python 3.12.3, pip 24.0), import versi
   1.5.1 + default trust `untrusted`, CLI lint 78.4/100 exit 0.
   Perintah + output + hash berkas terpasang lengkap di
   `docs/CLEAN-INSTALL.md`, dan berkas itu masuk manifest baru.
2. **Checkout bersih**: salinan repo tanpa `build/`, `*.egg-info`,
   `__pycache__` menjalankan `python3 -m unittest discover tests`
   (180 tests OK) dan `python3 scripts/verify_release.py --check`
   (VERIFIKASI OK, read-only).
3. **Verifier symlink deterministik**: symlink apa pun ditolak —
   valid, rusak (broken, sebelumnya lolos diam-diam karena
   `is_file()` False), dan keluar-root (sebelumnya targetnya yang
   dihash). Dilaporkan terurut `SYMLINK <rel> -> <target>`, exit 1;
   mode generate menolak menulis manifest. Dibuktikan
   `tests/test_cycle006.py`.

## Cakupan + pengecualian verifier (persis)

- **Cakupan**: semua berkas reguler di bawah root repo — root,
  `.github/`, `.gitignore`, `aether_prompt_optimizer/`,
  `benchmarks/`, `docs/`, `examples/`, `scripts/`, `skills/`,
  `tests/`. Beda/hilang/ekstra tak terdaftar -> exit 1.
- **Pengecualian**: direktori root `build/`,
  `aether_prompt_optimizer.egg-info/`, `.git/`; bytecode
  `__pycache__/*.pyc`; manifest itu sendiri
  (`docs/VERIFICATION-manifest.json`, self-hash mustahil konsisten —
  hash finalnya diterbitkan di laporan rilis eksternal sebagai trust
  anchor; manifest tidak bertanda tangan, tamper+rehash konsisten
  hanya terdeteksi terhadap hash yang dipin itu).
- **Symlink**: tidak pernah diterima di cakupan — termasuk symlink
  `.pyc` di `__pycache__`, symlink bernama `build/`/`*.egg-info`,
  dan symlink di dalamnya; satu-satunya pengecualian isi `.git/`.
  Entri non-reguler (FIFO/socket/device) juga ditolak. `--check`
  read-only harfiah (`sys.dont_write_bytecode`, tanpa `.pyc` baru).
  Direktori kosong tidak dihash (bukan berkas).

## Batas klaim

Security-aware/constrained — bukan hardened/injection-proof/
production-ready. Security assurance **HOLD**, Level 2 **BLOCKED**
tanpa model nyata. CI workflow dicoba sekali; hasil 403 dicatat bila
terjadi (izin GitHub App, bukan bukti bug optimizer).
