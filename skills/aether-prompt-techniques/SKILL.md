---
name: aether-prompt-techniques
description: "Taksonomi dan pemilihan teknik prompting dari 48 repo inti + registry 502 repo: struktur, role, few-shot, CoT/self-consistency/ToT, ReAct, RAG grounding, structured output, konflik antar-teknik. Pakai saat memilih teknik untuk tugas baru atau menjelaskan trade-off teknik prompt."
version: 1.5.1
license: MIT (sintesis orisinal AETHER/SALSA)
---

# AETHER Prompt Techniques

Sumber taksonomi: `~/workspace/prompt-optimization/repo/docs/TECHNIQUES.md`
(sintesis orisinal, atribusi repo per teknik, label bukti
[Terbukti]/[Praktik mapan]/[Klaim komunitas]) dan `docs/STUDY-48.md`.
Katalog mesin: `aether_prompt_optimizer.router.TECHNIQUES` (20 teknik,
keluarga, biaya relatif 1-5, konflik, kapan dipakai).

## Prosedur memilih teknik

1. Profil tugas dulu, jangan tumpuk teknik:
   `cd ~/workspace/prompt-optimization/repo && python3 -m aether_prompt_optimizer route --text "<tugas>" --json`
2. Ambil rekomendasi berperingkat; periksa `conflicts` dan terapkan
   resolusinya. Konflik kunci:
   - CoT tampak vs JSON-only -> penalaran internal, output JSON murni.
   - Self-consistency/ToT vs latensi/biaya -> turunkan sampling/search
     atau longgarkan anggaran eksplisit.
   - Kompresi vs prefix cache -> kompresi hanya tier volatile.
   - Few-shot vs kompresi -> contoh lebih sedikit tapi representatif.
   - Role/persona vs security hardening -> invarian keamanan di atas persona.
   - Direct answer vs reasoning -> tugas sederhana jawab langsung.
3. Terapkan teknik terpilih lewat template toolkit bila ada
   (`template reasoning|react|rag|coding|image|video|schema|few-shot`),
   lalu verifikasi dengan skill payung `aether-prompt-optimizer`
   (lint -> optimize -> security).

## Peta keluarga teknik

- **Struktur**: prompt berlabel (peran/tugas/batasan/format), instruksi
  positif + batas eksplisit, delimiter data tak tepercaya, template berversi.
- **Contoh**: few-shot 2-8 representatif, contoh sebagai spesifikasi format,
  Auto-CoT, few-shot selector TF-IDF di toolkit.
- **Reasoning**: CoT terstruktur, dekomposisi, self-consistency, ToT/GoT
  (mahal — hanya bila evaluator + anggaran ada; pertimbangkan thinking
  budget internal model reasoning modern dulu).
- **Agent**: ReAct terbatas (pikir-aksi-observasi, batas langkah/tool),
  pola system prompt agentik, skill format progressive disclosure.
- **Grounding**: RAG bersitasi `[S1]` + abstain, query rewrite/HyDE dari
  literatur primer.
- **Output**: JSON Schema + validator, constrained decoding via adapter
  guidance/outlines.
- **Optimizer**: signature deklaratif (DSPy), Pareto reflektif (GEPA),
  textual gradient (TextGrad), critique-refine (PromptWizard) — dibangun
  ulang di toolkit; paket asli via adapter opsional.
- **Efisiensi**: tier cache-friendly, kompresi volatile (skill
  `aether-prompt-cache-compression`).
- **Keamanan/evaluasi**: skill `aether-prompt-security-eval`.

## Atribusi & batas lisensi

Adopsi 48 inti: MODUL 13 / ADAPTER 7 / REFERENSI 18 / LEGAL-HOLD+LICENSE-UNKNOWN 5 / PROMPT-CORPUS+DATASET 3 / HISTORIS+SUNSET 2
(`docs/adoption-matrix.csv`). Karantina NC/arsip/tanpa lisensi
(trigaten CC BY-NC-SA, anthropics/courses CC BY-NC+arsip, snwfdhmp
CC BY-NC, NirDiamant custom NC, rag-from-scratch tanpa LICENSE,
promptflow pensiun, promptbench arsip) tidak diadopsi — teknik generik
diambil dari sumber berlisensi bersih (dair-ai MIT, promptslab Apache-2.0,
dsb.). Koleksi system-prompt leak hanya pelajaran struktur, isinya tidak
disalin. Klaim komunitas wajib diukur sendiri sebelum diadopsi.

## Cycle 001

Optimizer adalah heuristik deterministik, bukan GEPA/DSPy/TextGrad/PromptWizard. Baseline+kandidat wajib lulus release gate fail-closed; prompt non-releasable tidak boleh diterbitkan. Benchmark pilot-001 sintetis bukan bukti LLM nyata. Lihat `repo/benchmarks/pilot-001/` dan `repo/docs/PROVENANCE.md`.

## Cycle 002

Trust dari provenance eksplisit (bukan kata teks); baseline digerbang sebelum model; skor dipisah sumbernya; optimize(strategy=, budget=); Public Synthetic Holdout; harness LLM nyata BLOCKED tanpa akses model.

## Cycle 003 (v1.3.0)

Default provenance unknown/trust untrusted; protected hanya system/developer eksplisit; metadata IR utuh sepanjang pipeline; effective policy hash mencakup custom invariants; mock hanya via MockExecution interface; ModelRequest terpisah ScoringRecord; coverage benchmark identik; Level 2 LLM nyata BLOCKED tanpa akses model.

## Cycle 004 (v1.5.0)

Few-shot budget tidak terlampaui, pilihan hanya kandidat terevaluasi penuh; pool duplikat didedup.

## Cycle 006 (v1.5.1)

- Clean-install log diperbarui aktual dari artefak rilis (`docs/CLEAN-INSTALL.md`: commit dasar, hash wheel + berkas terpasang, versi Python/pip, output CLI/unittest/verify_release pada checkout bersih).
- Verifier rilis: symlink apa pun (valid/rusak/keluar-root) ditolak deterministik; cakupan/pengecualian terdokumentasi di `docs/VERIFICATION-v1.5.1.md`.
- Security assurance tetap HOLD; Level 2 tetap BLOCKED tanpa model nyata.
