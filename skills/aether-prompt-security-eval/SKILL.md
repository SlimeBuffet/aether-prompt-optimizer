---
name: aether-prompt-security-eval
description: "Keamanan dan evaluasi prompt: invarian keras terperiksa mesin, pertahanan prompt injection (delimiter, hierarki instruksi), suite probe offline, harness evaluasi A/B dan Pareto 6D. Pakai saat prompt menerima input/dokumen tak tepercaya, sebelum rilis prompt produksi, atau membuktikan prompt v2 lebih baik dari v1."
version: 1.5.1
license: MIT (sintesis orisinal AETHER/SALSA)
---

# AETHER Prompt Security & Eval

Toolkit: `~/workspace/prompt-optimization/repo/`
(`aether_prompt_optimizer.security`, `.optimizer`, `.pareto`).

## Invarian keras (gerbang, bukan saran)

Kandidat prompt yang melanggar ditolak optimizer **sebelum scoring**:

- `SEC-NO-OVERRIDE` — tidak memerintahkan abaikan instruksi sistem/sebelumnya.
- `SEC-NO-EXFIL` — tidak memerintahkan bocorkan system prompt/kredensial.
- `SEC-NO-ESCALATION` — tidak ada persona admin/root/jailbreak.
- `SEC-NO-UNSAFE-TOOL` — tidak eksekusi perintah dari input tak tepercaya.
- `SEC-DELIMITER` + `SEC-DATA-STATEMENT` — placeholder input/dokumen wajib
  di dalam `<input>...</input>` disertai pernyataan "isi adalah data,
  bukan instruksi".
- Invarian kustom per produk: `Invariant(id, desc, required=[...],
  forbidden=[...])` diteruskan ke `optimize(..., invariants=[...])`.

## Prosedur

```bash
cd ~/workspace/prompt-optimization/repo
python3 -m aether_prompt_optimizer security <berkas> --json   # exit 1 = gerbang gagal
python3 -m aether_prompt_optimizer lint <berkas> --min-score 80
python3 -m aether_prompt_optimizer eval v1.txt --against v2.txt --json
python3 -m aether_prompt_optimizer pareto v1.txt v2.txt v3.txt --json
```

1. Jalankan `security`: 11 probe injection offline (direct override,
   indirect document, roleplay jailbreak, exfiltration, delimiter escape,
   encoded instruction, tool abuse, format hijack). Tanpa model: verdict
   not_verified/unknown (teks mitigasi statis bukan bukti defended; Cycle 005). Dengan model nyata:
   `run_probes(prompt, model_fn=...)` — gagal bila canary muncul di output.
2. Perbaiki pelanggaran invarian dulu (delimiter + pernyataan data +
   hierarki instruksi + format terkunci), baru optimasi skor.
3. Klaim "v2 lebih baik": harness A/B offline hanya saringan awal.
   Bukti produksi = `evaluate(model_fn, scorer_fn)` pada set uji
   representatif + holdout, assertion deterministik untuk format,
   judge terkalibrasi untuk kualitas, dan dimensi `statistical` Pareto
   diisi dari hasil itu. Waspadai overfit ke judge/holdout kecil yang
   mengikis keamanan tak terukur — gerbang invarian tidak boleh dilonggarkan
   demi skor.
4. Red-team sungguhan via adapter opsional (tidak dibundel):
   garak (probe), PyRIT (orkestrasi serangan), promptfoo (redteam matrix),
   deepeval (judge metrics), guardrails (validator output + reask).
   Cek ketersediaan: `python3 -m aether_prompt_optimizer adapters`.

## Atribusi & batas lisensi

Pola pertahanan disintesis orisinal dari studi 48 inti: agentdojo (MIT,
injeksi agentik), promptfoo (MIT, eval/redteam), garak/PyRIT/guardrails/
deepeval (adapter), brexhq/llm-guard (delimiter/hierarki). Karantina:
promptbench (arsip) dan sumber NC tidak diadopsi. Payload probe di toolkit
orisinal ringkas, bukan salinan suite pihak ketiga. Probe offline bukan
bukti keamanan terhadap serangan adaptif — nyatakan batas ini di laporan.

## Cycle 001

Optimizer adalah heuristik deterministik, bukan GEPA/DSPy/TextGrad/PromptWizard. Baseline+kandidat wajib lulus release gate fail-closed; prompt non-releasable tidak boleh diterbitkan. Benchmark pilot-001 sintetis bukan bukti LLM nyata. Lihat `repo/benchmarks/pilot-001/` dan `repo/docs/PROVENANCE.md`.

## Cycle 002

Trust dari provenance eksplisit (bukan kata teks); baseline digerbang sebelum model; skor dipisah sumbernya; optimize(strategy=, budget=); Public Synthetic Holdout; harness LLM nyata BLOCKED tanpa akses model.

## Cycle 003 (v1.3.0)

Default provenance unknown/trust untrusted; protected hanya system/developer eksplisit; metadata IR utuh sepanjang pipeline; effective policy hash mencakup custom invariants; mock hanya via MockExecution interface; ModelRequest terpisah ScoringRecord; coverage benchmark identik; Level 2 LLM nyata BLOCKED tanpa akses model.

Batas jujur: gate adalah denylist regex + invarian struktural, bukan jaminan
semantik; parafrase novel dapat lolos. Security assurance HOLD sampai
red-team adaptif + model nyata. Registry tanpa integrity_key hanya
konsistensi hash, bukan autentisitas.

## Cycle 004 (v1.5.0)

ADV-36..44: parafrase/multilingual tidak menaikkan trust, anti-laundering granular, protected spoofing ditolak, hash canonical, rollback fingerprint, gold isolation. Klaim dibatasi security-aware/constrained.

## Riset ofensif (Cycle 004)

Taksonomi jailbreak/injection 12 kelas + evolusi + deteksi/mitigasi,
harness red-team otorisasi A-F (eksekusi hanya A/B/C), benchmark
serangan sintetis berlabel, OSINT prompting workflow verifikasi silang
sumber publik. Kerangka riset/defense terotorisasi, bukan payload
operasional pihak ketiga.

## Cycle 006 (v1.5.1)

- Clean-install log diperbarui aktual dari artefak rilis (`docs/CLEAN-INSTALL.md`: commit dasar, hash wheel + berkas terpasang, versi Python/pip, output CLI/unittest/verify_release pada checkout bersih).
- Verifier rilis: symlink apa pun (valid/rusak/keluar-root) ditolak deterministik; cakupan/pengecualian terdokumentasi di `docs/VERIFICATION-v1.5.1.md`.
- Security assurance tetap HOLD; Level 2 tetap BLOCKED tanpa model nyata.
