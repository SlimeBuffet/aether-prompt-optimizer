# Teknik Prompting — Sintesis Orisinal dari Repo Lolos Registry

Sumber: repo lolos di `registry.json` (502 repo; capture 2026-12-07).
README/dokumentasi 45 repo kunci dibaca via raw URL (`readme_cache/`,
`fetch_readmes.py`); tidak ada script/installer asing yang dijalankan, dan
tidak ada koleksi prompt berlisensi tidak kompatibel yang disalin — isi
dokumen ini sintesis orisinal dengan atribusi repo sumber per teknik.

Label bukti:
- **[Terbukti]** — ada paper/benchmark publik yang mendukung.
- **[Praktik mapan]** — dipakai luas di tool/produksi, bukti kuantitatif terbatas.
- **[Klaim komunitas]** — klaim repo/komunitas, belum terverifikasi independen;
  wajib diukur sendiri sebelum diadopsi.

---

## 1. Struktur & instruksi

- **Prompt terstruktur berlabel** — pisahkan peran, tujuan, konteks, aturan,
  format output, dan contoh ke dalam seksi berjudul (Markdown/XML) agar model
  tidak mencampur instruksi dengan data. LangGPT memformalkan ini sebagai
  Role/Profile/Goal/Rules/Workflow/Initialization; POML memakai markup
  deklaratif untuk orkestrasi prompt; priompt memakai JSX agar struktur prompt
  bisa dikomposisi seperti komponen. **[Praktik mapan]**
  Sumber: `langgptai/LangGPT`, `microsoft/poml`, `anysphere/priompt`,
  `anthropics/prompt-eng-interactive-tutorial`, `dair-ai/Prompt-Engineering-Guide`.
- **Instruksi positif + batas eksplisit** — nyatakan apa yang harus dilakukan,
  bukan hanya larangan; tambahkan batas (panjang, bahasa, cakupan, kapan
  berhenti/menolak). **[Praktik mapan]** Sumber: `brexhq/prompt-engineering`,
  `microsoft/promptbase`.
- **Delimiter untuk data tak tepercaya** — bungkus input pengguna/dokumen
  dalam penanda jelas dan nyatakan isinya data, bukan instruksi (lihat §14).
  **[Praktik mapan]** Sumber: `brexhq/prompt-engineering` (prompt hacking),
  `protectai/llm-guard`.
- **Variabel & template berversi** — prompt sebagai template dengan variabel
  bernama, disimpan/difversi seperti kode, bukan string lepas di aplikasi.
  **[Praktik mapan]** Sumber: `pezzolabs/pezzo`, `langfuse/langfuse`,
  `bigscience-workshop/promptsource`, `promptslab/Promptify`.
- **Kepemilikan prompt & konteks** — jangan serahkan prompt/konteks sepenuhnya
  ke framework; miliki formatnya sendiri agar bisa diaudit dan dioptimasi.
  **[Praktik mapan]** Sumber: `humanlayer/12-factor-agents` (Factor 2–3).

## 2. Role / persona

- **Role terstruktur, bukan sekadar "kamu adalah ahli X"** — role efektif bila
  disertai profil keahlian, tujuan, aturan keputusan, dan workflow; persona
  kosong memberi efek kecil dan tidak konsisten. **[Klaim komunitas]** untuk
  persona generik; **[Praktik mapan]** untuk role terstruktur.
  Sumber: `langgptai/LangGPT`, `jnMetaCode/agency-agents-zh` (koleksi persona).
- **Persona perilaku hemat** — instruksi gaya yang mengubah perilaku kerja
  agent (mis. senior dev malas yang menolak kode tak perlu; jawaban ultra
  ringkas hemat token). Efeknya nyata pada gaya/panjang output, tetapi angka
  penghematan yang diklaim repo belum terverifikasi independen.
  **[Klaim komunitas]** Sumber: `DietrichGebert/ponytail`,
  `JuliusBrussee/caveman`, `multica-ai/andrej-karpathy-skills` (CLAUDE.md).
- **Anti-slop / humanizer** — aturan gaya eksplisit untuk menghilangkan pola
  tulisan AI generik. **[Klaim komunitas]** Sumber: `blader/humanizer`.
- **Pelajari pola system prompt produk, jangan salin isinya** — koleksi leak
  berguna untuk memahami arsitektur instruksi (hierarki, tool description,
  batas keamanan), tetapi isinya milik produk lain dan tidak boleh dibundel.
  **[Praktik mapan]** Sumber: `asgeirtj/system_prompts_leaks`,
  `elder-plinius/CL4R1T4S`, `Piebald-AI/claude-code-system-prompts`.

## 3. Few-shot

- **Few-shot in-context** — beri 2–8 contoh input→output yang mewakili
  distribusi tugas, termasuk kasus tepi; urutan dan label yang konsisten
  lebih penting daripada jumlah besar. Fondasi: GPT-3 few-shot learners.
  **[Terbukti]** Sumber: `openai/gpt-3`, `dair-ai/Prompt-Engineering-Guide`.
- **Contoh sebagai spesifikasi format** — contoh sekaligus mengunci format
  output; gabungkan dengan skema (§9) untuk hasil yang bisa diparse.
  **[Praktik mapan]** Sumber: `567-labs/instructor`, `dottxt-ai/outlines`.
- **Auto-CoT / contoh reasoning otomatis** — bangkitkan contoh rantai
  penalaran secara otomatis lalu saring keragamannya, mengurangi kerja manual
  menulis contoh CoT. **[Terbukti]** Sumber: `amazon-science/auto-cot`.
- **PromptSource** — katalog prompt per dataset untuk eksperimen few-shot yang
  reproduksibel. **[Praktik mapan]** Sumber: `bigscience-workshop/promptsource`.

## 4. Chain-of-Thought & reasoning

- **CoT eksplisit** — minta penalaran langkah demi langkah sebelum jawaban
  akhir untuk soal multi-langkah; untuk model reasoning modern, CoT paksa
  sering tidak perlu dan bisa boros token — ukur per model. **[Terbukti]**
  Sumber: `dair-ai/Prompt-Engineering-Guide`, `FranxYao/chain-of-thought-hub`,
  `Timothyxxx/Chain-of-ThoughtsPapers`.
- **Zero-shot CoT** — pemicu singkat "berpikir langkah demi langkah" sebagai
  baseline murah sebelum menulis contoh. **[Terbukti]** Sumber: panduan di
  `dair-ai/Prompt-Engineering-Guide`.
- **Multimodal CoT** — rantai penalaran yang menggabungkan teks dan gambar.
  **[Terbukti]** Sumber: `amazon-science/mm-cot`.
- **Benchmark reasoning, bukan anekdot** — nilai teknik reasoning pada
  benchmark tetap (hub CoT, lm-evaluation-harness), bukan satu contoh.
  **[Terbukti]** Sumber: `FranxYao/chain-of-thought-hub`,
  `EleutherAI/lm-evaluation-harness`.

## 5. Self-consistency & verifikasi diri

- **Self-consistency** — sampling beberapa jalur penalaran (temperatur > 0)
  lalu ambil jawaban mayoritas; menukar biaya token dengan akurasi pada soal
  yang jawabannya bisa divoting. **[Terbukti]** (literatur Wang dkk.; dibahas
  di `dair-ai/Prompt-Engineering-Guide`).
- **Battle-testing prompt** — bandingkan varian prompt berdampingan pada set
  uji yang sama sebelum memilih. **[Praktik mapan]**
  Sumber: `ianarawjo/ChainForge`, `hegelai/prompttools`, `promptfoo/promptfoo`.
- **Loop builder–verifier** — satu agent membangun, agent/prompt lain
  memverifikasi terhadap kriteria eksplisit, ulangi sampai lulus.
  **[Klaim komunitas]** Sumber: `robonuggets/gauntlet-loop`,
  `obra/superpowers` (workflow verifikasi).

## 6. Dekomposisi: least-to-most, Tree/Graph of Thoughts

- **Least-to-most** — pecah soal menjadi subsoal berurutan, selesaikan dari
  yang termudah, pakai hasil sebelumnya sebagai konteks. **[Terbukti]**
  (literatur; dirangkum `dair-ai/Prompt-Engineering-Guide`).
- **Tree of Thoughts** — eksplorasi beberapa cabang penalaran, evaluasi
  cabang, backtrack bila buntu; cocok untuk perencanaan/pencarian, mahal
  untuk soal sederhana. **[Terbukti]** Sumber: `princeton-nlp/tree-of-thought-llm`,
  `kyegomez/tree-of-thoughts`.
- **Graph of Thoughts** — generalisasi ToT: gabung/cabang/daur ulang simpul
  penalaran sebagai graf. **[Terbukti]** Sumber: `spcl/graph-of-thoughts`.
- **Prompt chaining** — pipeline prompt kecil berurutan (ekstrak → nilai →
  tulis) lebih mudah diuji daripada satu prompt raksasa. **[Praktik mapan]**
  Sumber: `MIATECHPARTNERS/PromptChains`, `microsoft/promptflow`.

## 7. ReAct & agent prompting

- **ReAct** — selang-seling Thought–Action–Observation dengan tool; instruksi
  harus menetapkan format aksi, kapan berhenti, dan cara menangani error tool.
  **[Terbukti]** (literatur Yao dkk.; pola di `dair-ai/Prompt-Engineering-Guide`,
  `humanlayer/12-factor-agents`).
- **Agent kecil terfokus + state eksplisit** — agent sempit dengan konteks
  yang dimiliki sendiri, error diringkas ke konteks, manusia dihubungi via
  tool call. **[Praktik mapan]** Sumber: `humanlayer/12-factor-agents`.
- **Skill sebagai paket prompt (SKILL.md)** — instruksi prosedural modular
  dengan progressive disclosure: metadata ringkas selalu terlihat, isi penuh
  dimuat saat relevan; menghemat konteks dibanding satu system prompt besar.
  **[Praktik mapan]** Sumber: `anthropics/skills`, `agentskills/agentskills`,
  `obra/superpowers`, `mattpocock/skills`, `affaan-m/ECC`.
- **Context engineering** — disiplin memilih/menyusun isi context window
  (instruksi, contoh, tool, memori, hasil retrieval) sebagai pengganti
  "prompt engineering" sempit. **[Praktik mapan]**
  Sumber: `muratcankoylan/Agent-Skills-for-Context-Engineering`,
  `coleam00/context-engineering-intro`, `ace-agent/ace`.
- **Workflow spec-driven** — meta-prompt yang memaksa agent menulis
  spesifikasi/rencana dulu, baru implementasi, dengan gerbang verifikasi.
  **[Klaim komunitas]** Sumber: `gsd-build/get-shit-done`, `obra/superpowers`.

## 8. RAG prompting

- **Grounding + sitasi** — instruksikan menjawab hanya dari konteks yang
  diberikan, kutip sumber, dan akui bila konteks tidak cukup; sertakan
  contoh penolakan yang benar. **[Praktik mapan]**
  Sumber: `brexhq/prompt-engineering` (embedding data, citations),
  `dair-ai/Prompt-Engineering-Guide` (RAG).
- **Pisahkan instruksi dari dokumen** — dokumen hasil retrieval adalah data
  tak tepercaya; bungkus dengan delimiter dan abaikan instruksi di dalamnya
  (injection via dokumen, §14). **[Praktik mapan]** Sumber: `protectai/llm-guard`,
  `guardrails-ai/guardrails`.
- **Kompresi chunk sebelum masuk prompt** — ringkas/padatkan tool output dan
  chunk RAG agar konteks muat dan murah. **[Klaim komunitas]** untuk angka
  penghematan; mekanismenya masuk akal dan terukur sendiri.
  Sumber: `headroomlabs-ai/headroom`, `microsoft/LLMLingua`.

## 9. Output format & schema

- **Structured output terikat skema** — definisikan skema (Pydantic/JSON
  Schema/regex/grammar), validasi, retry otomatis saat gagal; jauh lebih
  andal daripada "jawab dalam JSON" tanpa penegakan. **[Praktik mapan]**
  Sumber: `567-labs/instructor`, `dottxt-ai/outlines`, `guardrails-ai/guardrails`.
- **Klasifikasi label tertutup** — batasi output ke himpunan label (Literal/
  enum) untuk routing/kategorisasi. **[Praktik mapan]** Sumber: `dottxt-ai/outlines`.
- **Format ringkas hemat token** — serialisasi data prompt yang lebih padat
  daripada JSON berulang (mis. TOON) untuk konteks besar. **[Klaim komunitas]**
  Sumber: `toon-format/toon`.
- **Prompt sebagai markup/komponen** — POML (markup orkestrasi) dan priompt
  (JSX) membuat struktur prompt bisa diuji dan dikomposisi. **[Praktik mapan]**
  Sumber: `microsoft/poml`, `anysphere/priompt`.

## 10. Kompresi prompt & hemat token

- **LLMLingua** — kompresi prompt dengan model kecil yang membuang token
  ber-perplexity rendah; rasio besar dilaporkan paper, kualitas wajib diukur
  per tugas. **[Terbukti]** Sumber: `microsoft/LLMLingua`.
- **Kompresi konteks agent** — padatkan tool output/log/file sebelum mencapai
  LLM; bedakan kompresi lossless (dedup, potong log) dari lossy (ringkasan).
  **[Klaim komunitas]** Sumber: `headroomlabs-ai/headroom`,
  `mksglu/context-mode`.
- **Gaya output ringkas** — instruksi persona hemat kata mengurangi token
  output; risiko: detail penting ikut terpotong. **[Klaim komunitas]**
  Sumber: `JuliusBrussee/caveman`, `DietrichGebert/ponytail`.
- **Progressive disclosure skill** — muat instruksi penuh hanya saat relevan
  (§7), bukan semua di system prompt. **[Praktik mapan]**
  Sumber: `anthropics/skills`, `muratcankoylan/Agent-Skills-for-Context-Engineering`.

## 11. Cache-friendly prefix ordering

Prinsip ini berasal dari mekanisme prefix/KV caching di inference engine
(vLLM, SGLang) dan cache semantik (GPTCache) — ketiganya **bukan** repo lolos
registry (tidak ditemukan query stars≥1000 berbasis prompt), dicantumkan
sebagai konteks mekanisme sesuai tugas, bukan sebagai hasil discovery.

- **Stabil di depan, dinamis di belakang** — susun prompt: system prompt &
  aturan tetap → skema/tool tetap → contoh few-shot tetap → konteks dokumen
  yang jarang berubah → riwayat → input pengguna terakhir. Prefix yang sama
  persis antar-request bisa memakai ulang KV cache; perubahan di awal
  membatalkan cache sesudahnya. **[Terbukti]** sebagai mekanisme prefix
  caching; besar penghematan bergantung provider/engine — ukur sendiri.
- **Jangan taruh penanda unik di awal** — timestamp, ID sesi, nama pengguna,
  atau urutan acak di baris pertama menghancurkan cache hit untuk seluruh
  prompt. Pindahkan ke bagian akhir. **[Praktik mapan]**
- **Serialisasi deterministik** — urutan kunci JSON, urutan tool, dan
  whitespace harus konsisten antar-request; template berversi (§1) membantu.
  **[Praktik mapan]** Sumber pendukung: `pezzolabs/pezzo`, `langfuse/langfuse`
  (manajemen/versi prompt), `toon-format/toon` (serialisasi padat).
- **Cache semantik berbeda dari prefix cache** — GPTCache-style menyimpan
  jawaban untuk query mirip; risiko jawaban basi/salah konteks, perlu ambang
  kemiripan + invalidasi. **[Klaim komunitas]** untuk klaim hematnya.

## 12. Optimasi otomatis

- **DSPy** — program (signature + modul) dikompilasi menjadi prompt + contoh
  yang dioptimasi terhadap metrik; prompt ditulis oleh optimizer, bukan
  manusia. **[Terbukti]** Sumber: `stanfordnlp/dspy`, `ax-llm/ax` (TypeScript).
- **APE (Automatic Prompt Engineer)** — bangkitkan kandidat instruksi dari
  contoh, nilai, pilih terbaik. **[Terbukti]** Sumber: `keirp/automatic_prompt_engineer`.
- **GEPA** — optimasi reflektif evolusioner: mutasi prompt berdasarkan
  umpan balik bahasa alami dari kegagalan, bukan hanya skor skalar.
  **[Terbukti]** (paper GEPA) Sumber: `gepa-ai/gepa`.
- **PromptWizard** — optimasi prompt + contoh secara iteratif berbasis umpan
  balik tugas. **[Terbukti]** Sumber: `microsoft/PromptWizard`.
- **TextGrad** — "gradien tekstual": kritik bahasa alami dirambatkan mundur
  untuk memperbaiki variabel teks (termasuk prompt). **[Terbukti]**
  Sumber: `zou-group/textgrad`.
- **OPRO / meta-prompt optimizer** — LLM sebagai optimizer yang mengusulkan
  prompt baru dari riwayat skor. **[Terbukti]** (literatur OPRO; pola sama di
  `linshenkx/prompt-optimizer`, `mshumer/gpt-prompt-engineer`).
- **Soft prompt / prompt tuning** — vektor prompt terlatih (P-tuning v2,
  OpenPrompt, CoOp visual) untuk model terbuka; bukan teks yang bisa dibaca.
  **[Terbukti]** Sumber: `THUDM/P-tuning-v2`, `thunlp/OpenPrompt`, `KaiyangZhou/CoOp`.
- **Optimasi skill** — perlakukan SKILL.md sebagai variabel yang dilatih/
  dievolusi dengan gerbang evaluasi dan rollback. **[Klaim komunitas]**
  Sumber: `microsoft/SkillOpt`, `alchaincyf/darwin-skill`,
  `NousResearch/hermes-agent-self-evolution`.
- **Syarat semua optimizer**: set evaluasi representatif + metrik yang benar;
  optimizer akan mengeksploitasi metrik yang salah (Goodhart). **[Praktik mapan]**
  Sumber: `promptfoo/promptfoo`, `confident-ai/deepeval`.

## 13. Evaluasi prompt

- **Eval sebagai test suite** — prompt diuji seperti kode: kasus tetap,
  assertion (exact/regex/skema/LLM-judge), regresi di CI, red teaming.
  **[Praktik mapan]** Sumber: `promptfoo/promptfoo`, `confident-ai/deepeval`,
  `hegelai/prompttools`, `ianarawjo/ChainForge`.
- **Benchmark standar** — lm-evaluation-harness untuk perbandingan few-shot
  yang reproduksibel antar-model/prompt. **[Terbukti]**
  Sumber: `EleutherAI/lm-evaluation-harness`, `openai/evals`, `vibrantlabsai/ragas`.
- **LLM-as-judge dengan kalibrasi** — judge harus divalidasi terhadap label
  manusia pada sampel; waspadai bias posisi/panjang. **[Praktik mapan]**
  Sumber: `confident-ai/deepeval`, `muratcankoylan/Agent-Skills-for-Context-Engineering`.
- **Observability prompt produksi** — catat versi prompt, input, output,
  biaya, dan skor per request agar regresi terdeteksi. **[Praktik mapan]**
  Sumber: `langfuse/langfuse`, `comet-ml/opik`, `Arize-ai/phoenix`, `Helicone/helicone`.

## 14. Keamanan & pertahanan injection

- **Anggap semua teks non-sistem sebagai data** — instruksi hanya dari system/
  developer; isi pengguna, dokumen, tool output, dan web adalah data.
  Delimiter + pernyataan eksplisit membantu tetapi tidak cukup sendirian.
  **[Praktik mapan]** Sumber: `brexhq/prompt-engineering`, `protectai/llm-guard`.
- **Scanner input/output** — deteksi injection, PII, toksisitas, dan kebocoran
  sebelum/sesudah model. **[Praktik mapan]** Sumber: `protectai/llm-guard`,
  `protectai/rebuff`, `guardrails-ai/guardrails`, `superagent-ai/superagent`.
- **Guardrails terstruktur** — validator output (skema, fakta, format) dengan
  aksi koreksi/penolakan. **[Praktik mapan]** Sumber: `guardrails-ai/guardrails`.
- **Red teaming berkelanjutan** — uji jailbreak/injection dengan dataset dan
  fuzzing sebelum rilis; koleksi jailbreak hanya untuk pertahanan.
  **[Praktik mapan]** Sumber: `promptfoo/promptfoo` (red teaming),
  `verazuo/jailbreak_llms`, `yueliu1999/Awesome-Jailbreak-on-LLMs`,
  `cyberark/FuzzyAI`, `thu-coai/Safety-Prompts`.
- **Keamanan skill/agent** — SKILL.md dan tool description adalah permukaan
  serangan baru; pindai skill sebelum dipasang. **[Praktik mapan]**
  Sumber: `NVIDIA/SkillSpector`, `hashgraph-online/hol-guard`, `pipelock` (`pipelab-org/pipelock`).
- **Jangan andalkan kerahasiaan system prompt** — system prompt bisa bocor
  (lihat koleksi leak §2); rahasia dan otorisasi harus di luar prompt.
  **[Praktik mapan]** Sumber: `asgeirtj/system_prompts_leaks`.

## 15. Coding prompt

- **Rules/CLAUDE.md proyek** — instruksi persisten per repo: konvensi, perintah
  build/test, batas file, gaya commit. **[Praktik mapan]**
  Sumber: `PatrickJS/awesome-cursorrules`, `multica-ai/andrej-karpathy-skills`,
  `github/awesome-copilot`, `instructa/ai-prompts`.
- **Spec-first vibe coding** — prompt template untuk PRD/tech design sebelum
  kode, lalu implementasi bertahap dengan verifikasi. **[Klaim komunitas]**
  Sumber: `KhazP/vibe-coding-prompt-template`, `gsd-build/get-shit-done`,
  `obra/superpowers`.
- **Codebase→prompt** — ubah repo menjadi satu prompt terstruktur (pohon file
  + isi terpilih) untuk model konteks besar; pilih berkas relevan, jangan
  tuang semuanya. **[Praktik mapan]** Sumber: `mufeedvh/code2prompt`,
  `simonw/files-to-prompt`, `mpoon/gpt-repository-loader`, `cased/kit`.
- **Flow engineering generasi kode** — dekomposisi: pahami soal → rencana →
  kode → uji → perbaiki, bukan satu prompt "tulis programnya". **[Terbukti]**
  Sumber: `Codium-ai/AlphaCodium`.
- **Prompt improver hook** — perbaiki prompt pengguna yang kabur sebelum
  sampai ke coding agent. **[Klaim komunitas]**
  Sumber: `severity1/claude-code-prompt-improver`, `nidhinjs/prompt-master`.

## 16. Image / video prompt

- **Struktur prompt gambar** — subjek + aksi + lingkungan + gaya/medium +
  pencahayaan + komposisi/kamera + parameter model; urutan dan kosakata
  spesifik per model (Midjourney vs Stable Diffusion vs GPT Image).
  **[Praktik mapan]** Sumber: `willwulfken/MidJourney-Styles-and-Keywords-Reference`,
  `YouMind-OpenLab/awesome-nano-banana-pro-prompts`,
  `freestylefly/awesome-gpt-image-2`, `ai-boost/awesome-image-video-prompts`.
- **Negative prompt** — daftar yang harus dihindari (artefak, anatomi salah,
  teks) untuk model diffusion. **[Praktik mapan]**
  Sumber: `Physton/sd-webui-prompt-all-in-one`, `adieyal/sd-dynamic-prompts`.
- **Template dinamis & wildcard** — bahasa template (pilihan acak, variabel)
  untuk variasi prompt massal yang terkendali. **[Praktik mapan]**
  Sumber: `adieyal/sd-dynamic-prompts`, `wfjsw/danbooru-diffusion-prompt-builder`.
- **Prompt rewriting/enhancement** — model kecil menulis ulang prompt kasar
  menjadi terstruktur sebelum generasi. **[Terbukti]** (CVPR 2026)
  Sumber: `Hunyuan-PromptEnhancer/PromptEnhancer`, `soulteary/docker-prompt-generator`.
- **Image-to-prompt (reverse)** — turunkan prompt dari gambar acuan untuk
  reproduksi gaya/komposisi. **[Praktik mapan]**
  Sumber: `pharmapsychotic/clip-interrogator`, `LunarXuan/image-prompt-reverse`.
- **Prompt video sinematik** — shot, gerakan kamera, durasi, kontinuitas
  karakter, dan prompt per adegan; koleksi kasus dengan output nyata lebih
  berguna daripada daftar kata sifat. **[Klaim komunitas]**
  Sumber: `YouMind-OpenLab/awesome-seedance-2-prompts`,
  `LearnPrompt/awesome-seedance`, `ai-boost/awesome-image-video-prompts`.
- **Dataset prompt gambar** — DiffusionDB untuk mempelajari distribusi prompt
  nyata pengguna. **[Terbukti]** Sumber: `poloclub/diffusiondb`.

## 17. Multimodal

- **Set-of-Mark prompting** — tandai region gambar dengan label visual agar
  model bisa merujuk objek secara presisi. **[Terbukti]** Sumber: `microsoft/SoM`.
- **Multimodal CoT** — penalaran gabungan teks+gambar (§4). **[Terbukti]**
  Sumber: `amazon-science/mm-cot`.
- **Visual prompt tuning** — prompt lunak di ruang visual untuk adaptasi
  model vision. **[Terbukti]** Sumber: `KMnP/vpt`, `KaiyangZhou/CoOp`.
- **Prompt-to-prompt editing** — kendalikan edit gambar dengan mengubah token
  prompt sambil mempertahankan struktur. **[Terbukti]** Sumber: `google/prompt-to-prompt`.

## 18. Koleksi & cara belajar darinya

- Koleksi besar (`f/prompts.chat`, `ai-boost/awesome-prompts`,
  `rockbenben/ChatGPT-Shortcut`, `langgptai/wonderful-prompts`) berguna untuk
  menemukan pola tugas, bukan untuk disalin mentah: kualitas dan lisensi
  tiap prompt tidak seragam. Sintesiskan pola, tulis ulang, uji sendiri.
  **[Praktik mapan]**
- Fabric menunjukkan pola "pattern" modular: satu prompt = satu transformasi
  bernama yang bisa dirangkai lewat pipe. **[Praktik mapan]**
  Sumber: `danielmiessler/Fabric`.

---

## Ringkasan prioritas adopsi untuk toolkit optimasi

1. Template terstruktur berversi + serialisasi deterministik + prefix
   cache-friendly (§1, §11).
2. Structured output terikat skema dengan validasi/retry (§9).
3. Eval suite prompt (kasus tetap + assertion + red team) sebelum optimasi
   apa pun (§13, §14).
4. Optimizer otomatis (DSPy/GEPA/APE) hanya setelah metrik eval dipercaya (§12).
5. Kompresi konteks/prompt terukur per tugas, bukan klaim repo (§10).
6. Skill modular progressive-disclosure untuk agent, dipindai keamanannya (§7, §14).
