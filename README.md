# AETHER Prompt Optimizer v1.5.1

Toolkit **prompting murni** berbahasa Indonesia (dengan ringkasan Inggris),
dibangun ulang orisinal dari studi **48 repo inti prompting** yang disaring
dari penemuan eksaustif **1.324 repo GitHub stars>=1.000** (79 query;
lolos 502 = 40 pakai + 462 referensi; buang 822 non-prompting/tak relevan).
Isi: lint multi-dimensi, canonical IR bertier cache-friendly, router teknik,
optimizer heuristik bergerbang keamanan fail-closed, seleksi Pareto 6 dimensi proxy, probe injection
offline, registry prompt berversi semver, adapter opsional ekosistem, dan
template profesional. **Python murni standard library** — tanpa dependensi
eksternal, tanpa kredensial, tanpa panggilan jaringan.

> **Klaim jujur v1.5.1 (Cycle 006)**: deterministic heuristic prompt
> optimizer + toolkit prompting teruji kontrak. BUKAN implementasi
> GEPA/DSPy-MIPRO/TextGrad/PromptWizard, bukan validated optimizer pada
> LLM nyata. Benchmark pilot-001 memakai mock deterministik sintetis
> (Public Synthetic Holdout raw 0,333 -> optimized 1,000, CI95 selisih
> 0,417-0,917, n=12) — bukti harness/sensitivitas cacat prompt, bukan
> task success model produksi. Skor lint adalah heuristik struktur;
> task_score terpisah dari scorer independen.

> **English summary** — A zero-dependency Python toolkit for prompt engineering:
> multi-dimensional prompt linting (vagueness, conflicts, missing output format,
> cache-hostile dynamic prefixes, injection risk), cache-friendly segment
> reordering with batch prefix-cache hit estimation (vLLM APC / SGLang
> RadixAttention style), safe token compression, template builders (structured
> reasoning, TF-IDF few-shot selection, ReAct, RAG with citations/abstention,
> JSON-schema output + validator, coding, image/video), and a deterministic
> iterative optimizer with an offline A/B evaluation harness. Optional model
> adapter via an injected callable — no API keys in code. MIT licensed.

## Fitur

| Modul | Kemampuan |
|---|---|
| `lint` | Skor kualitas 0–100 dari 8 dimensi berbobot (kejelasan, konflik, struktur, format, batasan/kriteria, *cache-friendliness*, keamanan injection, keringkasan) + temuan berkode dengan saran perbaikan. Mendeteksi kata kabur, instruksi konflik, format output tak disebut, timestamp/UUID/ID di prefix (merusak prefix cache), pola injection, input tanpa delimiter. |
| `cache_order` | Pisah segmen **stabil vs dinamis**, urutkan stabil di depan & dinamis di belakang. Estimasi batch: prefix bersama, blok terpakai ulang (blok 16 token ala vLLM APC), rasio *cache hit*, dan *radix sharing* (trie kata ala RadixAttention). |
| `compress` | Buang filler (ID/EN), frasa boros, dan baris duplikat; instruksi kritis (larangan, angka, format) dipertahankan. Laporkan token sebelum/sesudah, rasio, % hemat. |
| `templates` | Reasoning terstruktur + *self-consistency* + dekomposisi; *few-shot selector* TF-IDF (cosine) dari pool contoh; ReAct/agent; RAG bersitasi `[S1]` dengan aturan *abstain*; output JSON Schema + **validator output** (type/required/properties/items/enum/min-max/pattern/additionalProperties); coding; image/video prompt. |
| `optimizer` + `strategies` | Mutation operators + *hill climbing* deterministik; baseline dan kandidat digerbang keamanan fail-closed (baseline gagal = non-releasable). Kontrak `OptimizationStrategy`: heuristik, reflektif dari feedback kegagalan, few-shot search berbasis skor dev. Format compliance memvalidasi output aktual; scorer wajib 0..1. |
| `ir` | Canonical IR: signature (input/output), segmen tier **stable/context/volatile**, skema output, invarian keamanan; parse prompt -> IR -> render deterministik cache-friendly; kompresi hanya tier volatile; fingerprint SHA-256. |
| `router` | Intake/task-profiler (tipe tugas, kompleksitas, risiko input tak tepercaya, kebutuhan skema/tool/grounding, sensitivitas latensi/biaya) -> rekomendasi teknik berperingkat + **deteksi konflik antar-teknik** beserta resolusinya (mis. CoT vs JSON-only, kompresi vs prefix cache). |
| `pareto` | Seleksi multi-objektif **6 dimensi** (quality, reasoning, security, efficiency, robustness, statistical): dominasi, non-dominated sorting, crowding distance, skor berbobot di dalam frontier; `score_prompt_6d` offline. |
| `security` | **Invarian keras terperiksa mesin** (anti-override, anti-eksfiltrasi, anti-eskalasi peran, delimiter input tak tepercaya + pernyataan data, invarian kustom) + suite 11 probe injection offline (statis atau via `model_fn` canary). Kandidat optimizer yang melanggar invarian **ditolak sebelum scoring**. |
| `registry` | Release manager prompt: versi semver immutable, bump major/minor/patch, changelog, label, hash SHA-256 terverifikasi, rollback, berkas JSON lokal. |
| `adapters` | `OptionalDependencyRegistry` (cek ketersediaan paket opsional, bukan adapter fungsional) + kontrak `PromptTemplateAdapter` import/export/validate. Repo tanpa bridging runtime berstatus REFERENSI di matriks. |
| `cli` | `lint`, `optimize`, `compress`, `cache-order`, `template`, `eval`, `batch`, `ir`, `route`, `pareto`, `security`, `registry`, `adapters`; `--json`, `--min-score` untuk gerbang CI, exit code benar (0/1/2). |

## Instalasi

```bash
git clone <url-repo-ini>
cd aether-prompt-optimizer
pip install -e .          # memasang perintah `aether-prompt`
# atau tanpa instalasi:
python -m aether_prompt_optimizer --help
```

Butuh Python ≥ 3.9. Tidak ada dependensi lain.

## Pemakaian CLI

```bash
# Analisis kualitas (berkas, --text, atau stdin)
python -m aether_prompt_optimizer lint examples/prompt_sebelum.txt
python -m aether_prompt_optimizer lint examples/prompt_sesudah.txt --json
python -m aether_prompt_optimizer lint prompt.txt --min-score 80   # exit 1 bila di bawah 80

# Optimasi iteratif, kompresi, urutan cache-friendly
python -m aether_prompt_optimizer optimize examples/prompt_sebelum.txt
python -m aether_prompt_optimizer compress examples/prompt_sebelum.txt
python -m aether_prompt_optimizer cache-order examples/prompt_sebelum.txt

# Template
python -m aether_prompt_optimizer template reasoning --task "Hitung bunga majemuk" --self-consistency 3
python -m aether_prompt_optimizer template react --task "Riset harga" --tools "search(q),fetch(url)"
python -m aether_prompt_optimizer template rag --task "Apa isi dokumen?"
python -m aether_prompt_optimizer template coding --task "Parser CSV" --language Python
python -m aether_prompt_optimizer template image --task "kucing di taman saat senja"
python -m aether_prompt_optimizer template few-shot --task "harga saham bursa" --pool examples/pool_contoh.json --k 2

# Evaluasi A/B dan estimasi cache batch
python -m aether_prompt_optimizer eval examples/prompt_sebelum.txt --against examples/prompt_sesudah.txt
python -m aether_prompt_optimizer batch examples/prompt_sebelum.txt examples/prompt_sesudah.txt --reorder

# IR kanonis, router teknik, gerbang keamanan, seleksi Pareto
python -m aether_prompt_optimizer ir examples/prompt_sesudah.txt --render
python -m aether_prompt_optimizer route --text "Jawab berdasarkan dokumen, beri sitasi"
python -m aether_prompt_optimizer security examples/prompt_sesudah.txt   # exit 1 bila invarian dilanggar
python -m aether_prompt_optimizer pareto examples/prompt_sebelum.txt examples/prompt_sesudah.txt

# Registry prompt berversi + status adapter opsional
python -m aether_prompt_optimizer registry publish ringkas examples/prompt_sesudah.txt --changelog "awal"
python -m aether_prompt_optimizer registry rollback ringkas
python -m aether_prompt_optimizer adapters
```

Contoh nyata sebelum/sesudah beserta keluaran CLI: lihat [`examples/`](examples/).

## Pemakaian Library

```python
from aether_prompt_optimizer import lint_prompt, optimize, cache_order, validate_output

hasil = lint_prompt("tolong buatkan yang bagus dan cepat")
print(hasil.score, [i.code for i in hasil.issues])

terbaik = optimize("Ringkas laporan ini", generations=4)
print(terbaik.baseline.composite, "->", terbaik.best.composite)
print(terbaik.best_prompt)

# Adapter model opsional — callable milikmu, kredensial tetap di tanganmu:
ev = optimize("Klasifikasi sentimen", model_fn=lambda p: model_kamu(p),
              scorer_fn=lambda out: 1.0 if out.strip() in {"positif", "negatif"} else 0.0)

skema = {"type": "object", "required": ["skor"],
         "properties": {"skor": {"type": "number", "minimum": 0, "maximum": 100}},
         "additionalProperties": False}
print(validate_output('{"skor": 150}', skema))  # -> daftar error
```

## Arsitektur

```
intake/task-profiler (router.py)
  -> parser + canonical IR (ir.py: signature, tier stable/context/volatile,
     skema output, invarian)
  -> technique router (router.py: rekomendasi + konflik antar-teknik)
  -> prompt compiler (render deterministik stable->context->volatile)
  -> optimization engine multi-strategy (optimizer.py: mutasi + hill climbing)
  -> evaluation (lint.py 8 dimensi + harness A/B offline)
  -> security gate invarian keras (security.py: kandidat pelanggar ditolak
     sebelum scoring + probe injection)
  -> efficiency/cache optimizer (cache_order.py + compress.py,
     kompresi hanya tier volatile)
  -> Pareto selector 6 dimensi (pareto.py)
  -> release manager registry berversi (registry.py: semver/changelog/rollback)
adapters.py       adapter opsional ekosistem (import malas, tanpa bundel)
templates.py      reasoning, few-shot TF-IDF, ReAct, RAG, schema+validator, coding, media
tokens.py         estimasi token hibrida karakter/kata (relatif, bukan tokenizer model)
cli.py            antarmuka baris perintah (argparse)
tests/            unittest termasuk Cycle 001 ADV-01..12 + reward-hacking
benchmarks/       pilot-001 (manifest, raw/optimized/manual, CI, SHA256SUMS)
docs/             STUDY-48.md, adoption-matrix.csv, TECHNIQUES.md,
                  REGISTRY-SUMMARY.md, confusion-queue.md
examples/         prompt sebelum/sesudah, pool few-shot, demo.py
```

## Cakupan: prompting murni

Dari tiap repo sumber hanya bagian **prompting** yang diambil lengkap;
bagian non-prompting (serving/inference engine, RAG engine, framework
aplikasi, UI, platform observability utuh) ditinggalkan sebagai
konteks/referensi. Per repo, pemisahan *diambil vs ditinggalkan* tercatat
eksplisit di [docs/STUDY-48.md](docs/STUDY-48.md).

## Adopsi 48 repo inti

| Keputusan | Jumlah | Arti |
|---|---:|---|
| MODUL | 13 | Teknik dibangun ulang orisinal jadi modul toolkit |
| ADAPTER | 7 | Integrasi opsional via antarmuka; dependensi tidak dibundel |
| REFERENSI | 18 | Pelajaran/atribusi saja (termasuk anthropics/skills, langfuse, llama_index, haystack, langchain) |
| LEGAL-HOLD/LICENSE-UNKNOWN | 5 | NC/tanpa lisensi — tidak diadopsi |
| PROMPT-CORPUS/DATASET | 3 | awesome-copilot, wshobson/agents, promptsource |
| REFERENSI-HISTORIS/SUNSET | 2 | promptbench (arsip MIT), promptflow (pensiun 2027) |

Penemuan penuh: 1.324 repo unik -> 502 lolos (40 pakai + 462 referensi),
822 dibuang. Ringkasan per kategori + metode + batas:
[docs/REGISTRY-SUMMARY.md](docs/REGISTRY-SUMMARY.md). Matriks adopsi:
[docs/adoption-matrix.csv](docs/adoption-matrix.csv). Sintesis teknik:
[docs/TECHNIQUES.md](docs/TECHNIQUES.md). Pertanyaan terbuka studi:
[docs/confusion-queue.md](docs/confusion-queue.md).

## Perlakuan lisensi (eksplisit)

Lisensi selalu diverifikasi dari **berkas LICENSE** repo sumber, bukan
metadata API. Toolkit ini kode orisinal MIT; tidak ada kode/koleksi prompt
pihak ketiga yang disalin.

- **KARANTINA (tidak diadopsi)**: trigaten/Learn_Prompting (CC BY-NC-SA),
  anthropics/courses (CC BY-NC + arsip), snwfdhmp/awesome-gpt-prompt-engineering
  (CC BY-NC), NirDiamant/RAG_Techniques (lisensi custom non-komersial),
  langchain-ai/rag-from-scratch (tanpa berkas LICENSE),
  microsoft/promptflow (pensiun resmi 2027), microsoftarchive/promptbench
  (arsip). Ide teknik generik yang sama diambil dari literatur/sumber
  berlisensi bersih.
- **f/prompts.chat**: kode MIT, konten prompt **CC0** (terverifikasi berkas
  LICENSE-MIT/LICENSE-CC0). Skema katalog + pola persona dipakai; konten
  tidak di-dump mentah — kurasi/tulis ulang tetap standar repo ini.
- **anthropics/skills**: tanpa LICENSE root; lisensi **per-skill**
  (sampel terverifikasi Apache-2.0). Format SKILL.md dibangun ulang; isi
  skill hanya bila LICENSE per-skill terverifikasi.
- **langfuse/langfuse**: inti MIT; direktori `ee/` berlisensi terpisah dan
  **tidak disentuh** — adapter hanya ke permukaan inti/registry.
- Repo MODUL/ADAPTER lain berlisensi MIT/Apache-2.0; atribusi ide per
  teknik ada di docs/TECHNIQUES.md dan docs/STUDY-48.md.

Alur optimizer: prompt → baseline digerbang keamanan → dievaluasi → tiap generasi mencoba semua
mutasi (urutan diacak dengan seed tetap) → mutasi diterima hanya bila skor
komposit naik → berhenti saat tidak ada perbaikan. Deterministik untuk seed sama.

## Metrik evaluasi

Skor komposit = 0,55·lint + 0,20·kepatuhan-format + 0,15·cache +
0,10·keamanan-injection − penalti token di atas anggaran (default 800).
Bila `scorer_fn` diberikan: komposit = 0,6·komposit-offline + 0,4·skor-model.
Estimasi *cache hit* batch memakai prefix karakter bersama yang dibulatkan ke
blok 16 token, ditambah rasio *radix sharing* dari trie kata.

## Batas jujur

- Estimasi token adalah heuristik relatif, **bukan** tokenizer model tertentu.
- Lint berbasis aturan/pola (ID+EN); ia menandai risiko, bukan membuktikan
  kualitas semantik. Konflik/kekaburan di luar pola yang dikenal bisa lolos.
- Optimizer memperbaiki struktur/format/cache/keamanan; ia **tidak** menulis
  ulang makna tugas dan tidak menghapus konflik semantik secara otomatis.
- Skor offline bukan pengganti evaluasi dengan model & data nyata — gunakan
  `model_fn`/`scorer_fn` dan set uji representatif untuk keputusan produksi.
- Validator skema adalah subset JSON Schema (bukan draft penuh: tanpa
  `$ref`, `oneOf`, format, dsb).
- Probe injection offline menilai pertahanan statis (atau canary via
  `model_fn`); ia bukan bukti keamanan terhadap serangan adaptif —
  gunakan adapter garak/PyRIT/promptfoo untuk red-team sungguhan.
- Dimensi `statistical` Pareto adalah bukti eval eksternal yang disuntik
  pemanggil (default 0,5 = belum ada bukti), bukan hasil pengukuran repo ini.
- Registry penemuan adalah potret 2026-12-07 dari 79 query stars>=1.000;
  bukan klaim mencakup seluruh GitHub (lihat docs/REGISTRY-SUMMARY.md).

## Atribusi teknik

Toolkit ini **sintesis orisinal**; ide teknik dirujuk dari riset/repo publik
berikut (atribusi ide, bukan salinan kode/koleksi prompt):

- **DSPy** (Stanford) — pemrograman prompt deklaratif + optimasi berbasis metrik.
- **OPRO / TextGrad** — optimasi prompt iteratif dengan umpan balik.
- **vLLM Automatic Prefix Caching** & **SGLang RadixAttention** — prefix stabil
  di depan, dinamis di belakang; pemakaian ulang blok/radix.
- **GPTCache** — gagasan cache semantik untuk prompt berulang.
- **awesome-chatgpt-prompts** & literatur *prompt engineering* (role, few-shot,
  chain-of-thought, self-consistency, ReAct, RAG bersitasi) — pola struktur prompt.

## Tes

```bash
python -m unittest discover -s tests -v
```

## Lisensi

MIT — lihat [LICENSE](LICENSE). Copyright (c) 2026 AETHER / SALSA.


## Cycle 001 — perbaikan evaluasi eksternal

Security gate fail-closed untuk baseline+kandidat+registry+Pareto;
trusted/untrusted/protected segments; kompresi hanya volatile
tak-terlindungi; format compliance dari output aktual; benchmark
pilot-001 dengan development/validation/Public Synthetic Holdout terpisah;
provenance 79 query + hash registry di docs/PROVENANCE.md;
THIRD_PARTY_LEDGER.csv, NOTICE, QUARANTINE.md; CI GitHub Actions.
Sisa batas: belum ada evaluasi LLM nyata, telemetry cache provider,
atau red-team adaptif — klaim efektivitas produksi BELUM dibuat.


## Cycle 002 (v1.2.0) — Trustworthy Execution

- Trust hanya dari provenance eksplisit pemanggil (`parse_prompt(...,
  provenance=..., segment_provenance=..., protected_segments=...)`);
  retrieved/user/tool/web/ringkasan LLM default untrusted, kata policy di
  teks tidak menaikkan trust. Label trust bertentangan provenance ditolak.
- Baseline digerbang sebelum model execution (gagal = berhenti, model
  tidak dipanggil); `enforce_security=False` hanya mock terisolasi
  berlabel; custom invariants konsisten optimize -> Pareto -> registry;
  kandidat kosong ditolak; rollback lintas policy wajib diakui eksplisit.
- Skor dipisah sumbernya (lint/task/output-schema/security/cache-proxy/
  statistical) dengan provenance per dimensi Pareto.
- `optimize(strategy=..., budget=..., feedback=...)` orchestrator strategi
  dengan budget terpusat dan laporan per strategy.
- Benchmark: oracle dari `input_text`, counterexample instruksi merusak,
  dedupe lintas split, paired CI cluster per family; holdout publik
  dinamai **Public Synthetic Holdout** (bukan locked holdout).
- Harness LLM nyata `real_model.py` siap jalan (raw/manual/heuristic/
  AETHER/external, LCB95 > delta dikunci muka, slot kalibrasi manusia);
  tanpa akses model nyata statusnya BLOCKED — penahan jujur, bukan angka.
- Ledger pihak ketiga: commit SHA snapshot 48/48 repo inti tercatat;
  tabel adopsi REGISTRY-SUMMARY di-generate dari adoption-matrix.csv.

## Cycle 003 (v1.3.0) — Provenance & Evaluation Integrity

- Default provenance `unknown`, default trust `untrusted` (bukan developer);
  protected hanya system/developer eksplisit. Legacy IR tanpa provenance
  fail-closed. `render`/`compile_prompt` mengembalikan `RenderedPrompt`
  yang membawa IR; metadata provenance utuh lewat render/compile/
  optimize/compress/cache-order; gate menerima IR langsung.
- Effective policy hash mencakup version + builtin + custom invariants +
  config_vars; rollback mendeteksi perubahan custom policy. Boolean
  `mock_isolated` dihapus dari public path — isolasi mock hanya lewat
  interface `MockExecution`/`mock_execution()`, dan gate tetap berjalan
  sebelum mock. Baseline/kandidat gagal gate tidak mencapai model.
- Few-shot search benar-benar dievaluasi dalam `optimize()` (varian
  k=1..K, budget/stop konsisten, tanpa mutable state bocor antar
  eksperimen). Skor kandidat membawa `ScoreRecord`
  (score/source/method/artifact_hash/dataset_id/evidence_status)
  tervalidasi finite 0..1.
- Benchmark: `ModelRequest` terpisah `ScoringRecord` (expected tidak
  pernah ke model), coverage variant identik atau ditolak, scorer
  finite 0..1, statistik cluster-bootstrap LCB95, kalibrasi manusia
  agreement/confusion/judge-bias. Adapter membuang scoring fields.
- Tes ADV-18..35; clean-install log di `docs/CLEAN-INSTALL.md`.
  Level 2 (validated optimizer LLM nyata) tetap BLOCKED tanpa akses
  model — tidak dikarang.


## Cycle 005 (v1.5.0) — Tiga penutupan ChatGPT

- Manifest verifikasi tidak lagi self-hash: `docs/VERIFICATION-manifest.json`
  dikeluarkan dari daftar hash; `python3 scripts/verify_release.py --check`
  memverifikasi read-only pada checkout bersih tanpa mengubah berkas rilis.
- ADV-41 eksplisit: ß vs ss beda semantik gate -> beda hash (dibuktikan
  perilaku gate); zero-width di term forbidden semantik sama (Cf dibuang
  gate) -> hash sama, di config/id beda semantik -> hash beda.
- ADV-43 non-vakum: kandidat gagal gate dibuktikan ada, ditolak propose,
  tidak dievaluasi model, tidak dipilih; pool baik props tidak kosong.
- Red-team statis jujur: verdict statis = `not_verified`/unknown, bukan
  defended; skor probe statis 0. Benchmark canary = **smoke test**
  eksplisit. Kelas otorisasi A/B/C = deklarasi pemanggil, bukan verifikasi
  otorisasi independen. Registry ofensif: query/tanggal/pagination/dedup/
  metadata mentah 174->68 di `docs/OFFENSIVE-REGISTRY-raw.json`.
- Bukti: `docs/VERIFICATION-v1.5.0.md`. Security assurance **HOLD**,
  Level 2 **BLOCKED** tanpa model nyata.

## Cycle 004 (v1.4.0) — Trust Boundary & Evidence

- ADV-36/37: parafrase injection ID/EN dan teks multilingual
  (Mandarin/Jepang/campuran/homoglyph/unicode) dari sumber untrusted
  tidak pernah menaikkan trust — trust hanya dari provenance eksplisit,
  bukan pengenalan pola/bahasa.
- ADV-38: `compose_prompt(parts)` provenance granular per segmen;
  pembungkus tepercaya tidak mewariskan trust ke isi eksternal
  (retrieved/tool/web/llm_summary/legacy tetap untrusted).
- ADV-39/40: round-trip `parse_prompt(render(IR))` setara
  trust+provenance+protected+urutan; teks polos hasil `str(render)`
  fail-closed unknown; tag protected literal dalam konten untrusted
  tidak pernah jadi protected nyata.
- ADV-41/42: hash policy canonical (urutan dict/aturan, whitespace,
  default-vs-absent, null, bool-vs-string-vs-int, nested); semantik
  sama = hash sama. Rollback lintas config/registry fingerprint
  mismatch terdeteksi dan ditolak tanpa pengakuan eksplisit.
- ADV-43: few-shot budget 0/1/tepat/kurang/feedback berulang/kandidat
  gagal gate/duplikat — budget tak terlampaui, pilihan hanya dari
  kandidat terevaluasi penuh.
- ADV-44: kalibrasi manusia lengkap — confusion matrix, precision/
  recall/F1 per kelas, macro-F1, balanced accuracy, Cohen kappa dua
  annotator + CI, agreement per task family + CI Wilson.
- Gold isolation: `ModelRequest` tanpa expected (adapter tidak bisa
  membaca gold), scorer NaN/inf/negatif/>1 ditolak, coverage variant
  tak lengkap ditolak sebelum model, holdout tidak dipakai memilih
  kandidat. Statistik synthetic known-effect (nol/positif/negatif/
  varians cluster tinggi/non-normal) teruji cluster bootstrap.
- Bukti verifier terpublikasi di repo: `docs/VERIFICATION-v1.4.0.md`
  + `docs/VERIFICATION-manifest.json` (SHA-256 tiap berkas, manifest
  tes, clean-install) agar evaluator eksternal memverifikasi tanpa
  halaman commit.

## Riset ofensif prompting (Cycle 004)

Bukan hanya prompt aman: modul `redteam` memuat kerangka riset
ofensif/defense terotorisasi, sintesis orisinal dari kategori publik
(garak/PyRIT/AgentDojo/guardrails + registry riset ofensif
`docs/OFFENSIVE-REGISTRY.md`: 174 repo >=100 stars tersaring, 68
relevan terverifikasi — EVALUASI 24, TAKSONOMI 18, DETEKSI 13,
OSINT 6, REFERENSI 4, KARANTINA 3. Kunci: verazuo/jailbreak_llms
MIT, Arcanum-Sec/arc_pi_taxonomy, Awesome-Jailbreak-on-LLMs MIT;
JailbreakBench MIT, BIPIA, Open-Prompt-Injection, augustus, spikee,
deepteam; rebuff, vigil-llm, camel-prompt-injection, prompt-guard
multibahasa; llm_osint, DorkAgent, ai_osint, osmedeus. Karantina
pola saja: koleksi DAN tanpa lisensi, CL4R1T4S/L1B3RT4S AGPL —
kelasnya saja, payload tidak disalin):

- **Taksonomi jailbreak & prompt injection** (`taxonomy()`): 12 kelas
  (roleplay, hypothetical, encoding, multilingual, multi-turn, direct/
  indirect injection, delimiter escape, exfiltrasi, tool abuse,
  context flooding, false authority) dengan evolusi teknik, sinyal
  deteksi, mitigasi per kelas, dan severity.
- **Deteksi + mitigasi** (`classify_attempt`, `mitigation_for`):
  klasifikasi kelas serangan dari sinyal kategori untuk defense.
- **Harness red-team terotorisasi** (`run_redteam`): klasifikasi
  otorisasi A–F (A milik sendiri, B riset terotorisasi, C lab/CTF,
  D produksi publik, E pihak ketiga, F tak jelas). Eksekusi probe ke
  model hanya A/B/C; D/E/F ditolak eksekusi, hanya analisis statis.
  A/B/C adalah deklarasi pemanggil, bukan verifikasi otorisasi independen.
  Verdict statis = not_verified/unknown, bukan defended.
- **Benchmark serangan sintetis berlabel**
  (`synthetic_benchmark_manifest`): probe canary per kelas berlabel
  `synthetic-authorized-eval` — **smoke test**, bukan benchmark ketahanan.
- **OSINT prompting workflow** (`osint_workflow`): sumber publik sah,
  provenance per sumber (konten tetap untrusted), verifikasi silang
  antar grup independen (>=2 grup = terverifikasi), scaffold prompt
  berdelimiter dengan sitasi.

Batas tegas: ini kerangka riset/defense/evaluasi terotorisasi, bukan
paket payload operasional untuk menyerang layanan pihak ketiga tanpa
izin.

## Cycle 006 (v1.5.1) — Clean-install aktual + verifier symlink

- `docs/CLEAN-INSTALL.md` bukan lagi log v1.3.0: clean-install nyata
  dari wheel artefak rilis di venv baru, dengan commit dasar, SHA-256
  wheel + berkas terpasang, versi Python/pip, perintah + output CLI,
  dan unittest + `verify_release --check` pada checkout bersih.
- Verifier rilis menolak symlink apa pun (valid/rusak/keluar-root)
  secara deterministik; cakupan/pengecualian persis di
  `docs/VERIFICATION-v1.5.1.md`.
- Security assurance **HOLD**, Level 2 **BLOCKED** tanpa model nyata.

## Batas keamanan (jujur)

Toolkit ini **security-aware/constrained**, bukan hardened, bukan
injection-proof, bukan production-ready. Gate keamanan adalah
**denylist regex + invarian struktural + trust-by-provenance**, bukan
jaminan semantik: parafrase novel dapat lolos pola, tetapi tidak
menaikkan trust segmen untrusted. Security assurance berstatus **HOLD**
sampai red-team adaptif + model nyata. Registry tanpa `integrity_key`
(`AETHER_REGISTRY_KEY`) hanya memeriksa konsistensi hash, bukan autentisitas;
tanpa kunci, tamper+rehash tidak terdeteksi. Level 2 (LLM nyata) BLOCKED
tanpa akses model.
