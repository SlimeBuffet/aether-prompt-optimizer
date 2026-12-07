# Ringkasan Registry Penemuan Repo Prompting (stars >= 1.000)

Capture: 2026-12-07. Dokumen ini ringkasan; registry penuh (1.324 baris,
berkas CSV/JSON/Markdown >200 KB) tidak dibundel ke repo ini agar paket
tetap ramping — angka dan metode di bawah cukup untuk mengaudit klaim
cakupan, dan studi detail 48 repo inti ada di [STUDY-48.md](STUDY-48.md)
beserta [adoption-matrix.csv](adoption-matrix.csv).

## Angka utama

| Tahap | Jumlah |
|---|---:|
| Repo unik ditemukan (79 query GitHub Search API, stars>=1000) | 1.324 |
| Lolos — **pakai** (bahan bangun ulang/adapter) | 40 |
| Lolos — **referensi** (pelajaran/atribusi) | 462 |
| **Total lolos** | **502** |
| Buang (bukan prompting murni / tak relevan) | 822 |
| Repo inti dipelajari detail (README + berkas LICENSE) | 48 |

## Per kategori x verdict

| Kategori | pakai | referensi | buang | total |
|---|---:|---:|---:|---:|
| agent-prompt | 0 | 155 | 0 | 155 |
| coding-prompt | 0 | 74 | 0 | 74 |
| image/video-prompt | 0 | 57 | 0 | 57 |
| teknik/guide | 7 | 47 | 0 | 54 |
| collection/library | 0 | 37 | 0 | 37 |
| security/injection | 6 | 26 | 0 | 32 |
| framework | 11 | 18 | 0 | 29 |
| optimizer | 11 | 14 | 0 | 25 |
| evaluasi | 5 | 18 | 0 | 23 |
| system-prompt leak/collection | 0 | 16 | 0 | 16 |
| lain (dibuang) | 0 | 0 | 822 | 822 |
| **Total** | **40** | **462** | **822** | **1.324** |

## Adopsi 48 repo inti

Tabel ini di-generate dari adoption-matrix.csv oleh scripts/generate_registry_summary.py (jangan edit tangan).

| Keputusan | Jumlah |
|---|---:|
| ADAPTER | 7 |
| LEGAL-HOLD | 4 |
| LICENSE-UNKNOWN | 1 |
| MODUL | 13 |
| PROMPT-CORPUS | 2 |
| PROMPT-DATASET | 1 |
| REFERENSI | 18 |
| REFERENSI-HISTORIS | 1 |
| SUNSET-REFERENCE | 1 |
| **Total** | **48** |

Detail per repo (lisensi dari berkas, bagian prompting diambil vs
non-prompting ditinggalkan, alasan): [STUDY-48.md](STUDY-48.md) dan
[adoption-matrix.csv](adoption-matrix.csv). Pertanyaan terbuka hasil
studi: [confusion-queue.md](confusion-queue.md). Sintesis teknik:
[TECHNIQUES.md](TECHNIQUES.md).

## Metode

1. **Penemuan eksaustif**: 79 istilah pencarian GitHub Search API publik
   (tanpa kredensial), semuanya dibatasi `stars:>=1000` — antara lain
   `prompt`, `prompting`, `prompt-engineering`, `system-prompt`,
   `prompt-optimization`, `chain-of-thought`, `few-shot`,
   `prompt-injection`, `DSPy`, `context engineering`,
   `topic:prompt-engineering`, `agent skills`, `llm evaluation`,
   `image prompt`, `video prompt`. Tidak ada query yang melebihi cap
   1.000 hasil API sehingga pemecahan rentang stars tidak diperlukan.
2. **Penyaringan**: metadata tiap repo diklasifikasikan ke kategori
   prompting murni (tabel di atas) dengan verdict pakai/referensi/buang;
   repo non-prompting (serving, framework aplikasi, UI, produk utuh)
   dibuang atau hanya permukaan prompting-nya yang dicatat.
3. **Studi detail 48**: README cabang default + berkas LICENSE dibaca
   untuk 48/48 repo inti; lisensi selalu dari berkas, bukan metadata API.
   Tidak ada script/installer/kode asing yang dijalankan.
4. **Bangun ulang orisinal**: teknik dari repo MODUL ditulis ulang sebagai
   kode stdlib baru dengan atribusi ide; tidak ada kode/koleksi prompt
   berlisensi tidak kompatibel yang disalin.

## Batas jujur metode

- Klaim sah: "semua yang ditemukan 79 query tercatat", **bukan** "semua
  repo prompting di GitHub". Repo di bawah 1.000 stars, repo tanpa kata
  kunci query di nama/deskripsi/topik, dan repo privat tidak tercakup.
- Stars adalah potret 2026-12-07; peringkat berubah seiring waktu.
- Klasifikasi 502 repo berbasis metadata; hanya 48 inti yang dibaca
  detail README+LICENSE-nya. Verdict referensi bukan jaminan kualitas.
- Lisensi repo referensi/karantina tidak diaudit sedalam 48 inti;
  sebelum memakai ulang isi repo mana pun, periksa berkas LICENSE-nya
  sendiri.
