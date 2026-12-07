# Clean-install log — v1.3.0 (Cycle 003)

Perintah (venv baru, di luar direktori repo):

```bash
python3 -m venv /tmp/cleanvenv
/tmp/cleanvenv/bin/pip install ~/workspace/prompt-optimization/repo
cd /tmp && /tmp/cleanvenv/bin/python -c "import aether_prompt_optimizer as a; print(a.__version__, a.parse_prompt('Ringkas').segments[0].trust)"
/tmp/cleanvenv/bin/aether-prompt lint --text "Ringkas laporan dengan format tabel"
```

Hasil terverifikasi: pip install exit 0; import dari
`/tmp/cleanvenv/lib/python3.12/site-packages/aether_prompt_optimizer/__init__.py`;
versi `1.3.0`; default trust `untrusted`; CLI `aether-prompt lint`
berjalan (skor 78.4/100 untuk contoh di atas). Python 3.12.3,
platform Linux-7.0.0-44-generic-x86_64-with-glibc2.39. Catatan: `--no-build-isolation` gagal di
venv polos karena setuptools tidak ada di venv; build isolation standar
(pip mengambil setuptools) berhasil.
