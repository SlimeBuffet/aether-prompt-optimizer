---
name: aether-prompt-cache-compression
description: "Prompt cache-friendly dan kompresi token: tier stable/context/volatile, prefix stabil untuk prefix cache (vLLM APC/SGLang RadixAttention), estimasi cache hit batch, kompresi aman hanya tier volatile. Pakai saat prompt dipanggil berulang, biaya/latensi token penting, atau konteks panjang perlu dihemat."
version: 1.5.1
license: MIT (sintesis orisinal AETHER/SALSA)
---

# AETHER Prompt Cache & Compression

Toolkit: `~/workspace/prompt-optimization/repo/`
(`.ir`, `.cache_order`, `.compress`).

## Prinsip tier

- **stable** — peran, aturan, format, invarian: identik antar-request,
  selalu di depan agar prefix cache (vLLM Automatic Prefix Caching blok
  16 token, SGLang RadixAttention) terpakai ulang. Jangan taruh
  timestamp/UUID/session-id/nama pengguna di sini — itu cache-hostile
  (lint menandainya `CACHE_HOSTILE_PREFIX`).
- **context** — dokumen/contoh yang berubah per tugas tapi bukan per request.
- **volatile** — input pengguna, tanggal, ID, pertanyaan terbaru: selalu
  paling belakang. **Kompresi hanya tier ini** (dan context terukur);
  mengompres tier stable membatalkan cache dan menghemat lebih sedikit
  daripada cache hit pada prompt berulang.

## Prosedur

```bash
cd ~/workspace/prompt-optimization/repo
python3 -m aether_prompt_optimizer ir <berkas> --render --compress-volatile
python3 -m aether_prompt_optimizer cache-order <berkas> --json
python3 -m aether_prompt_optimizer compress <berkas> --json
python3 -m aether_prompt_optimizer batch p1.txt p2.txt p3.txt --reorder --json
python3 -m aether_prompt_optimizer lint <berkas> --json   # dimensi cache_friendliness
```

1. Parse ke IR, periksa distribusi tier; pindahkan yang volatile ke belakang
   (`ir --render` melakukannya deterministik).
2. Estimasi batch: prefix bersama, blok terpakai ulang, rasio cache hit,
   radix sharing. Bandingkan sebelum/sesudah reorder.
3. Kompresi volatile: buang filler/frasa boros/baris duplikat; instruksi
   kritis (larangan, angka, format) dipertahankan toolkit. Laporkan token
   sebelum/sesudah + % hemat, dan verifikasi kualitas tidak turun
   (lint + eval A/B skill `aether-prompt-security-eval`).
4. Break-even: kompresi tier stable hanya masuk akal bila hasil kompresi
   dibekukan + berversi (registry semver) sehingga prefix barunya stabil
   lagi; ukur harga cached-token vs rasio kompresi sebelum memutuskan.

## Atribusi & batas lisensi

Pola disintesis orisinal: prompt caching netral-provider
(anthropics/claude-cookbooks MIT), prinsip prefix-cache sglang
(Apache-2.0, referensi — engine serving non-prompting ditinggalkan),
strategi kompresi microsoft/LLMLingua (MIT, modul — model kompresi
terlatih/GPU tidak dibundel), GPTCache (ide cache semantik). Estimasi
token toolkit heuristik relatif, bukan tokenizer model; angka cache hit
adalah estimasi blok/radix, bukan pengukuran provider — verifikasi di
metrik provider untuk keputusan biaya produksi.

## Cycle 001

Optimizer adalah heuristik deterministik, bukan GEPA/DSPy/TextGrad/PromptWizard. Baseline+kandidat wajib lulus release gate fail-closed; prompt non-releasable tidak boleh diterbitkan. Benchmark pilot-001 sintetis bukan bukti LLM nyata. Lihat `repo/benchmarks/pilot-001/` dan `repo/docs/PROVENANCE.md`.

## Cycle 002

Trust dari provenance eksplisit (bukan kata teks); baseline digerbang sebelum model; skor dipisah sumbernya; optimize(strategy=, budget=); Public Synthetic Holdout; harness LLM nyata BLOCKED tanpa akses model.

## Cycle 003 (v1.3.0)

Default provenance unknown/trust untrusted; protected hanya system/developer eksplisit; metadata IR utuh sepanjang pipeline; effective policy hash mencakup custom invariants; mock hanya via MockExecution interface; ModelRequest terpisah ScoringRecord; coverage benchmark identik; Level 2 LLM nyata BLOCKED tanpa akses model.

## Cycle 004 (v1.5.0)

Round-trip render/parse mempertahankan provenance; teks polos fail-closed unknown.

## Cycle 006 (v1.5.1)

- Clean-install log diperbarui aktual dari artefak rilis (`docs/CLEAN-INSTALL.md`: commit dasar, hash wheel + berkas terpasang, versi Python/pip, output CLI/unittest/verify_release pada checkout bersih).
- Verifier rilis: symlink apa pun (valid/rusak/keluar-root) ditolak deterministik; cakupan/pengecualian terdokumentasi di `docs/VERIFICATION-v1.5.1.md`.
- Security assurance tetap HOLD; Level 2 tetap BLOCKED tanpa model nyata.
