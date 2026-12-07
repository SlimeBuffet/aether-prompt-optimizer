---
name: aether-prompt-optimizer
description: "Payung optimasi prompt AETHER v1.5.1: lint, canonical IR bertier, router teknik, optimizer bergerbang keamanan, Pareto 6D, registry semver memakai toolkit lokal stdlib. Pakai saat menulis/memperbaiki/mengaudit prompt produksi, system prompt, atau prompt agent."
version: 1.5.1
license: MIT (kode orisinal AETHER/SALSA)
---

# AETHER Prompt Optimizer (payung)

Toolkit: `~/workspace/prompt-optimization/repo/` (paket
`aether_prompt_optimizer`, Python stdlib murni, tanpa kredensial/jaringan).
Bangun ulang orisinal dari studi 48 repo inti prompting (registry penemuan
1.324 repo stars>=1.000, lolos 502). Dokumen: `repo/docs/STUDY-48.md`,
`repo/docs/TECHNIQUES.md`, `repo/docs/REGISTRY-SUMMARY.md`.

## Prosedur wajib

Jalankan dari direktori repo (`cd ~/workspace/prompt-optimization/repo`):

1. **Lint dulu** — `python3 -m aether_prompt_optimizer lint <berkas> --json`
   (atau `--text "..."`). Catat skor + kode temuan; jangan menulis ulang
   prompt sebelum tahu cacatnya.
2. **Route** — `python3 -m aether_prompt_optimizer route --text "<tugas>" --json`
   untuk profil tugas, rekomendasi teknik, dan konflik antar-teknik.
   Hormati resolusi konflik (mis. JSON-only vs CoT tampak).
3. **IR** — `python3 -m aether_prompt_optimizer ir <berkas> --render`
   menormalisasi tier stable->context->volatile (cache-friendly).
4. **Optimize** — `python3 -m aether_prompt_optimizer optimize <berkas> --json`.
   Optimizer menolak kandidat yang melanggar invarian keamanan sebelum
   scoring; jangan menonaktifkan gerbang (`enforce_security`) tanpa alasan
   tertulis.
5. **Security** — `python3 -m aether_prompt_optimizer security <hasil>`
   wajib exit 0 sebelum prompt dinyatakan selesai.
6. **Bandingkan kandidat** — `pareto berkas1 berkas2 ...` (6 dimensi:
   quality/reasoning/security/efficiency/robustness/statistical).
7. **Rilis** — prompt produksi disimpan berversi:
   `registry publish <nama> <berkas> --changelog "..."`, rollback via
   `registry rollback <nama>`.

Skill pendamping: `aether-prompt-techniques` (taksonomi/pemilihan teknik),
`aether-prompt-security-eval` (injection + evaluasi),
`aether-prompt-cache-compression` (tier cache + kompresi volatile).

## Atribusi & batas lisensi

- Teknik disintesis orisinal; atribusi ide per repo di `docs/TECHNIQUES.md`
  dan `docs/STUDY-48.md` (MODUL 13 / ADAPTER 7 / REFERENSI 18 / LEGAL-HOLD+LICENSE-UNKNOWN 5 / PROMPT-CORPUS+DATASET 3 / HISTORIS+SUNSET 2).
- **Karantina — jangan adopsi/salin**: trigaten (CC BY-NC-SA),
  anthropics/courses (CC BY-NC + arsip), snwfdhmp (CC BY-NC),
  NirDiamant (custom NC), rag-from-scratch (tanpa LICENSE),
  promptflow (pensiun 2027), promptbench (arsip).
- f/prompts.chat: kode MIT, konten prompt CC0 — tetap kurasi/tulis ulang,
  bukan dump. anthropics/skills: lisensi per-skill (cek berkas), bukan root.
  langfuse: inti MIT saja, `ee/` tidak disentuh.
- Adapter ekosistem (DSPy/GEPA/TextGrad/PromptWizard/promptfoo/deepeval/
  garak/PyRIT/guardrails/langfuse/guidance/outlines) opsional, tidak
  dibundel: `python3 -m aether_prompt_optimizer adapters`.

## Batas jujur

Skor offline = heuristik struktur/keamanan/cache, bukan bukti kualitas
semantik di model nyata. Klaim "lebih baik" untuk produksi wajib evaluasi
model+data representatif (harness `evaluate(model_fn=..., scorer_fn=...)`)
dan dimensi statistical Pareto diisi dari bukti itu, bukan default.

## Cycle 001

Optimizer adalah heuristik deterministik, bukan GEPA/DSPy/TextGrad/PromptWizard. Baseline+kandidat wajib lulus release gate fail-closed; prompt non-releasable tidak boleh diterbitkan. Benchmark pilot-001 sintetis bukan bukti LLM nyata. Lihat `repo/benchmarks/pilot-001/` dan `repo/docs/PROVENANCE.md`.

## Cycle 002

Trust dari provenance eksplisit (bukan kata teks); baseline digerbang sebelum model; skor dipisah sumbernya; optimize(strategy=, budget=); Public Synthetic Holdout; harness LLM nyata BLOCKED tanpa akses model.

## Cycle 003 (v1.3.0)

Default provenance unknown/trust untrusted; protected hanya system/developer eksplisit; metadata IR utuh sepanjang pipeline; effective policy hash mencakup custom invariants; mock hanya via MockExecution interface; ModelRequest terpisah ScoringRecord; coverage benchmark identik; Level 2 LLM nyata BLOCKED tanpa akses model.

## Cycle 004 (v1.5.0)

Trust hanya provenance eksplisit; compose_prompt granular; round-trip render/parse setara; hash policy canonical; few-shot budget integrity; kalibrasi ADV-44. Security assurance HOLD, Level 2 BLOCKED tanpa model nyata.

## Cycle 006 (v1.5.1)

- Clean-install log diperbarui aktual dari artefak rilis (`docs/CLEAN-INSTALL.md`: commit dasar, hash wheel + berkas terpasang, versi Python/pip, output CLI/unittest/verify_release pada checkout bersih).
- Verifier rilis: symlink apa pun (valid/rusak/keluar-root) ditolak deterministik; cakupan/pengecualian terdokumentasi di `docs/VERIFICATION-v1.5.1.md`.
- Security assurance tetap HOLD; Level 2 tetap BLOCKED tanpa model nyata.
