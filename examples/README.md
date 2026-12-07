# Contoh Nyata: Sebelum / Sesudah

- `prompt_sebelum.txt` — prompt bermasalah: timestamp+ID di awal (cache-hostile),
  kata kabur, konflik "singkat tapi sangat detail", duplikat, tanpa format,
  placeholder input tanpa delimiter.
- `prompt_sesudah.txt` — versi perbaikan manual: peran, tugas, batasan, format,
  kriteria periksa, delimiter `<input>`, konteks dinamis di akhir.
- `pool_contoh.json` — pool few-shot untuk selektor TF-IDF.
- `demo.py` — demo library end-to-end: `python examples/demo.py`.

## Keluaran CLI nyata

```console
$ python -m aether_prompt_optimizer lint examples/prompt_sebelum.txt
Skor kualitas: 43.0/100  (token~62, kata=38)
Dimensi:
  clarity                     40.0 [####......]
  specificity_no_conflict     65.0 [######....]
  structure                   40.0 [####......]
  format_spec                 20.0 [##........]
  constraints_criteria        25.0 [##........]
  cache_friendliness          40.0 [####......]
  injection_safety            55.0 [#####.....]
  conciseness                 85.0 [########..]
Temuan:
  [WARNING] VAGUE: Kata kabur terdeteksi: bagus, beberapa, cepat, dan lain-lain, mungkin
  [ERROR] CONFLICT: Instruksi konflik: singkat vs sangat detail/panjang
  [WARNING] NO_FORMAT: Format output tidak disebut
  [WARNING] CACHE_HOSTILE_PREFIX: Konten dinamis (timestamp/tanggal) di awal prompt ...
  [WARNING] UNDELIMITED_INPUT: Placeholder input tanpa delimiter ...
  [WARNING] DUPLICATE_LINES: 1 baris duplikat
  ... (11 temuan total, masing-masing dengan saran perbaikan)

$ python -m aether_prompt_optimizer lint examples/prompt_sesudah.txt
Skor kualitas: 100.0/100  (token~107, kata=68)
Temuan: tidak ada.

$ python -m aether_prompt_optimizer optimize examples/prompt_sebelum.txt
Baseline: composite=39.15 lint=43.0 token~62
Terbaik : composite=91.37 lint=84.3 token~170
--- PROMPT TEROPTIMASI ---
Kamu adalah spesialis senior yang teliti dan jujur soal ketidakpastian.
## Periksa sebelum menjawab
...
## Format Output
...
## Konteks Dinamis (per-request)
2026-12-07T09:52:00 session_id=abc-123
...

$ python -m aether_prompt_optimizer compress examples/prompt_sebelum.txt
Token ~62 -> ~41 (hemat 33.9%, rasio 0.661)

$ python -m aether_prompt_optimizer eval examples/prompt_sebelum.txt --against examples/prompt_sesudah.txt
A composite=39.15 | B composite=100.0 | pemenang=B (selisih 60.85)

$ python -m aether_prompt_optimizer template few-shot \
    --task "harga saham di bursa turun" --pool examples/pool_contoh.json --k 2
## Contoh
Input: saham naik tajam di bursa hari ini
Output: finansial
Input: inflasi turun, bank sentral menahan suku bunga
Output: finansial
```

Catatan jujur: optimizer menaikkan struktur/format/cache/keamanan, tetapi
kekaburan & konflik semantik pada teks tugas asli tetap perlu keputusan manusia
(lihat "Batas jujur" di README utama) — karena itu lint hasil optimasi 84,3,
bukan 100 seperti perbaikan manual.
