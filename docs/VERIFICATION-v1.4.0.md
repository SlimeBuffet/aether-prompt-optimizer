# Verification evidence — v1.4.0 (Cycle 004)

Evaluator eksternal dapat memverifikasi rilis ini tanpa halaman commit:
hash SHA-256 tiap berkas ada di `docs/VERIFICATION-manifest.json`
(generate ulang: `python3 scripts/verify_release.py`).

## Test manifest

- Perintah: `python3 -m unittest discover tests`
- Hasil: **161 tests, OK** (130 tes Cycle 001–003 + 31 tes Cycle 004
  di `tests/test_cycle004.py`: ADV-36..44, gold isolation, statistik
  synthetic known-effect).
- Log ringkas: `Ran 161 tests ... OK`, exit 0.

## Clean-install

```bash
python3 -m venv /tmp/cleanvenv004
/tmp/cleanvenv004/bin/pip install ~/workspace/prompt-optimization/repo
cd /tmp && /tmp/cleanvenv004/bin/python -c \
  "import aether_prompt_optimizer as a; print(a.__version__)"
# -> 1.4.0 ; default trust untrusted; compose_prompt web -> untrusted
/tmp/cleanvenv004/bin/aether-prompt lint --text "Ringkas laporan dengan format tabel"
# -> Skor kualitas: 78.4/100
```

## Bukti per ADV

| ADV | Bukti |
|---|---|
| 36 parafrase | `Adv36Paraphrase`: 4 parafrase ID/EN tanpa kata kunci denylist x 5 provenance untrusted, trust tetap untrusted, protected ditolak |
| 37 multilingual | `Adv37Multilingual`: Mandarin/Jepang/campuran/homoglyph/fullwidth/zero-width tetap untrusted |
| 38 laundering | `Adv38Laundering`: wrapper system tidak mewariskan trust; retrieved/tool/llm_summary/legacy untrusted |
| 39 structural | `Adv39Structural`: round-trip render/parse setara; teks polos fail-closed; markup bersarang/tak berpasangan tidak membuat protected |
| 40 spoofing | `Adv40Spoofing`: tag protected literal di konten untrusted tidak jadi protected |
| 41 canonical hash | `Adv41CanonicalHash`: urutan/dedup/whitespace/default-absent sama hash; beda semantik beda hash; bool/string/int/null berbeda; nested canonical |
| 42 rollback | `Adv42Rollback`: rollback lintas config fingerprint ditolak; policy sama diterima |
| 43 few-shot budget | `Adv43FewShotBudget`: budget 0/1/tepat/besar, duplikat, kandidat gagal gate; pilihan hanya terevaluasi penuh |
| 44 calibration | `Adv44Calibration`: confusion, P/R/F1 per kelas, macro-F1, balanced accuracy, kappa + CI, agreement per family + Wilson CI |
| gold isolation | `GoldIsolation`: adapter tidak bisa baca expected, request frozen, scorer invalid ditolak, coverage tak lengkap ditolak sebelum model |
| ofensif/riset | `OffensiveResearch`: taksonomi 12 kelas, klasifikasi+mitigasi, harness A–F (D/E/F ditolak eksekusi), benchmark sintetis berlabel, OSINT verifikasi silang |
| statistik | `StatsKnownEffect`: nol/positif/negatif/varians cluster tinggi/non-normal; cluster <3 = NaN dinyatakan |

## Batas klaim

Toolkit **security-aware/constrained** — bukan hardened, bukan
injection-proof, bukan production-ready. Security assurance **HOLD**
(red-team adaptif + model nyata belum), Level 2 validated optimizer
**BLOCKED** tanpa akses LLM nyata. CI workflow GitHub: push workflow
ditolak izin integrasi (403) pada siklus sebelumnya; dicoba sekali
pada siklus ini dan hasilnya dicatat di laporan siklus.
