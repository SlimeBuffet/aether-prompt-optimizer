# Verification evidence — v1.5.0 (Cycle 005)

Tiga penutupan ChatGPT atas v1.4.0 conditional:

1. **Manifest self-hash**: `docs/VERIFICATION-manifest.json` dikeluarkan
   dari daftar hash-nya sendiri. Verifikasi read-only pada checkout
   bersih: `python3 scripts/verify_release.py --check` — menghitung
   ulang semua hash, exit 1 bila beda/hilang/ekstra, tidak menulis
   berkas apa pun (dibuktikan tes: hash+mtime manifest tak berubah).
2. **ADV-41/43 non-vakum**: ß vs ss beda semantik gate (forbidden
   "straße" tidak menangkap "STRASSE") -> beda hash; zero-width di term
   forbidden semantik sama (gate membuang Cf, perilaku identik) -> hash
   sama, di config var/id beda semantik -> hash beda. ADV-43: kandidat
   gagal gate dibuktikan ada dan buruk, ditolak `propose`, tidak
   dievaluasi model, tidak dipilih; pool baik `props` tidak kosong.
3. **Red-team statis jujur**: verdict statis = `not_verified`/unknown,
   bukan defended; skor probe statis 0. Benchmark canary dilabeli
   eksplisit **smoke test**. Kelas otorisasi A/B/C = deklarasi
   pemanggil, bukan verifikasi otorisasi independen. Registry ofensif
   dapat diaudit: query pattern/tanggal/pagination/dedup/metadata
   mentah 174->68 di `docs/OFFENSIVE-REGISTRY-raw.json` (query persis
   per kategori tidak tersimpan Cycle 004 — dinyatakan jujur).

## Tes + clean-install

- `python3 -m unittest discover tests` — **170 tests OK**.
- Manifest: 74 berkas, `--check` OK; SHA-256 manifest final diterbitkan
  di laporan Cycle 005 (trust anchor eksternal; manifest tak bertanda
  tangan, tamper konsisten hanya terdeteksi terhadap SHA yang dipin).
- Clean-install artefak sama: venv bersih + pip install -> versi 1.5.0,
  redteam statis not_verified, CLI lint 78.4/100.

## Batas klaim

Security-aware/constrained — bukan hardened/injection-proof/
production-ready. Security assurance **HOLD**, Level 2 **BLOCKED**
tanpa model nyata. CI workflow dicoba sekali; hasil 403 dicatat bila
terjadi.
