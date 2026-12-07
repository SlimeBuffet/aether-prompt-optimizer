# STUDI 48 REPO INTI PROMPTING — Bahan Bangun Ulang 1 Repo Toolkit Prompting

Tanggal: 2026-12-07. Pekerja C. Metode: README cabang default (main, lalu master) + berkas LICENSE dibaca dari raw.githubusercontent.com untuk 48/48 repo; tidak ada script/installer/kode asing dijalankan. Stars = verifikasi parent 2026-12-07 (discovered.json/chatgpt file); `>=1000*` = parent memverifikasi >=1.000 tetapi angka persis tidak ada di berkas parent yang dapat dibaca pekerja ini — ditandai eksplisit, tidak dikarang. Lisensi selalu dari berkas, bukan metadata API.

**Penajaman SALSA 2026-12-07 10:05 WIB diterapkan:** repo gabungan = murni skill/toolkit prompting. Dari tiap repo hanya bagian prompting yang diambil lengkap; bagian non-prompting (serving, RAG engine, framework aplikasi, UI) ditinggalkan sebagai konteks/referensi. Setiap entri memuat eksplisit *Diambil (prompting)* vs *Ditinggalkan (non-prompting)*.

Keputusan adopsi: **MODUL** teknik dibangun ulang orisinal jadi modul toolkit; **ADAPTER** integrasi opsional via antarmuka, dependensi tidak dibundel; **REFERENSI** pelajaran/atribusi saja; **KARANTINA** lisensi tak jelas/non-komersial/arsip/risiko — tidak diadopsi.

Ringkasan: MODUL 13 · ADAPTER 7 · REFERENSI 18 · LEGAL-HOLD 4 + LICENSE-UNKNOWN 1 · total 48.


## Kategori: panduan

### dair-ai/Prompt-Engineering-Guide
- URL: https://github.com/dair-ai/Prompt-Engineering-Guide · Stars (parent): 80612 · Status: aktif (push 2026-03)
- Lisensi (dari berkas): MIT (LICENSE.md)
- Fungsi inti & teknik khas: Panduan teknik prompting terlengkap: zero/few-shot, CoT, self-consistency, generate-knowledge, chaining, ToT, RAG, ART, APE, Active-Prompt, DSP, PAL, ReAct, multimodal CoT, graph prompting; elemen prompt, settings, risiko adversarial/faktualitas/bias.
- **Diambil (prompting):** Taksonomi teknik + kriteria pemilihan teknik + elemen prompt sebagai katalog/router orisinal.
- **Ditinggalkan (non-prompting):** Situs Nextra, kursus berbayar, terjemahan, daftar model.
- Tumpang tindih: trigaten, promptslab, snwfdhmp (panduan); princeton ToT (satu teknik).
- **Adopsi: MODUL** → modul tujuan: technique-catalog + technique-router. Alasan: MIT; fondasi taksonomi router, dibangun ulang orisinal bukan salin teks.

### trigaten/Learn_Prompting
- URL: https://github.com/trigaten/Learn_Prompting · Stars (parent): 4748 · Status: push terakhir 2025-01
- Lisensi (dari berkas): CC BY-NC-SA 4.0 (LICENSE)
- Fungsi inti & teknik khas: Kursus prompting interaktif (Learn Prompting): dasar sampai teknik lanjutan + riset.
- **Diambil (prompting):** Tidak diadopsi; hanya diketahui keberadaannya sebagai pembanding cakupan.
- **Ditinggalkan (non-prompting):** Seluruh isi kursus & situs.
- Tumpang tindih: dair-ai (cakupan sama, lisensi bersih).
- **Adopsi: KARANTINA** → modul tujuan: -. Alasan: NonCommercial+ShareAlike tidak kompatibel repo publik berpotensi komersial; dair-ai menutup kebutuhan yang sama.

### anthropics/courses
- URL: https://github.com/anthropics/courses · Stars (parent): >=1000* · Status: arsip (parent) ; cabang master
- Lisensi (dari berkas): CC BY-NC 4.0 (LICENSE)
- Fungsi inti & teknik khas: 5 kursus: API fundamentals, prompt engineering interactive tutorial, real-world prompting, prompt evaluations, tool use.
- **Diambil (prompting):** Tidak diadopsi (arsip+NC); topik eval/tool-use diambil dari sumber MIT (claude-cookbooks).
- **Ditinggalkan (non-prompting):** Notebook kursus, materi SDK.
- Tumpang tindih: claude-cookbooks, dair-ai.
- **Adopsi: KARANTINA** → modul tujuan: -. Alasan: Arsip + NonCommercial; pengganti MIT tersedia.

### promptslab/Awesome-Prompt-Engineering
- URL: https://github.com/promptslab/Awesome-Prompt-Engineering · Stars (parent): 6474 · Status: aktif
- Lisensi (dari berkas): Apache-2.0 (LICENSE)
- Fungsi inti & teknik khas: Daftar kurasi raksasa: paper survei, prompt optimization, compression, reasoning, ICL, agentic, multimodal, structured output, injection/security.
- **Diambil (prompting):** Peta literatur per keluarga teknik sebagai bibliografi/atribusi; penemuan paper primer.
- **Ditinggalkan (non-prompting):** Daftar tautan mentah, kursus promosi.
- Tumpang tindih: dair-ai, snwfdhmp.
- **Adopsi: REFERENSI** → modul tujuan: bibliografi teknik. Alasan: Awesome-list bukan teknik; nilai = indeks literatur.

### snwfdhmp/awesome-gpt-prompt-engineering
- URL: https://github.com/snwfdhmp/awesome-gpt-prompt-engineering · Stars (parent): 1653 · Status: push 2026-02
- Lisensi (dari berkas): CC BY-NC 4.0 (LICENSE.md)
- Fungsi inti & teknik khas: Awesome-list GPT: roadmap, guides, techniques, collections, papers, injection, plugins.
- **Diambil (prompting):** Tidak diadopsi.
- **Ditinggalkan (non-prompting):** Seluruh daftar.
- Tumpang tindih: promptslab (Apache, lebih lengkap).
- **Adopsi: KARANTINA** → modul tujuan: -. Alasan: NonCommercial; promptslab menutup fungsi sama.

### microsoft/generative-ai-for-beginners
- URL: https://github.com/microsoft/generative-ai-for-beginners · Stars (parent): 124980 · Status: aktif
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: 21 lesson GenAI: prompt engineering, chat apps, RAG, agents, fine-tuning, responsible AI, multimodal.
- **Diambil (prompting):** Urutan belajar prompting dasar + pola lesson sebagai referensi kurikulum skill.
- **Ditinggalkan (non-prompting):** Lesson non-prompting (deploy, fine-tune, aplikasi), terjemahan.
- Tumpang tindih: ai-agents-for-beginners, dair-ai.
- **Adopsi: REFERENSI** → modul tujuan: kurikulum prompting dasar. Alasan: Terlalu luas/non-prompting; prompting-nya dasar dan tumpang dair-ai.

### openai/openai-cookbook
- URL: https://github.com/openai/openai-cookbook · Stars (parent): >=1000* · Status: aktif
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Resep API OpenAI: prompting, embeddings, fine-tuning, evals, function calling, multimodal.
- **Diambil (prompting):** Pola prompt/eval khas OpenAI sebagai referensi portabilitas antar-provider.
- **Ditinggalkan (non-prompting):** Kode resep, integrasi API, fine-tuning.
- Tumpang tindih: claude-cookbooks (cermin Anthropic).
- **Adopsi: REFERENSI** → modul tujuan: pola prompting provider. Alasan: Provider-spesifik; pelajaran dipindah ke IR netral-provider, bukan modul.

### anthropics/claude-cookbooks
- URL: https://github.com/anthropics/claude-cookbooks · Stars (parent): >=1000* · Status: aktif
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Resep Claude: capabilities, tool use, multimodal, advanced techniques (termasuk prompt caching, extended thinking, citations).
- **Diambil (prompting):** Pola prompt caching (prefix stabil), tool-use prompting, sitasi/grounding — dibangun ulang netral-provider.
- **Ditinggalkan (non-prompting):** Kode notebook, integrasi pihak ketiga, SDK.
- Tumpang tindih: openai-cookbook; LLMLingua/sglang (efisiensi).
- **Adopsi: MODUL** → modul tujuan: cache-friendly-prompting + tool-use-prompting. Alasan: MIT; sumber pola cache-friendly paling konkret di 48.


## Kategori: koleksi

### f/prompts.chat
- URL: https://github.com/f/prompts.chat · Stars (parent): 179373 · Status: aktif
- Lisensi (dari berkas): Ganda: kode MIT (LICENSE-MIT), konten prompt CC0 1.0 (LICENSE-CC0); LICENSE menjelaskan pembagian
- Fungsi inti & teknik khas: Perpustakaan prompt komunitas terbesar + buku interaktif prompting + bots/bot teams + MCP/CLI.
- **Diambil (prompting):** Skema katalog prompt (peran, variabel, kategori) + kurasi terbatas prompt CC0 dengan atribusi; pola persona/role prompting.
- **Ditinggalkan (non-prompting):** Aplikasi web Next.js, Prisma, self-hosting, plugin.
- Tumpang tindih: 0xeb, dontriskit, fabric (koleksi).
- **Adopsi: MODUL** → modul tujuan: prompt-catalog (skema + kurasi CC0). Alasan: CC0 membuat konten prompt legal dipakai; tetap dikurasi/ditulis ulang, bukan dump mentah.

### 0xeb/TheBigPromptLibrary
- URL: https://github.com/0xeb/TheBigPromptLibrary · Stars (parent): 5565 · Status: aktif
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Koleksi system prompt, custom instructions, jailbreak, dan prompt proteksi GPT dari banyak provider.
- **Diambil (prompting):** Pelajaran struktur system prompt + pola proteksi instruksi (defensif) sebagai referensi analisis.
- **Ditinggalkan (non-prompting):** Isi prompt bocor/jailbreak mentah — tidak disalin (provenans & risiko).
- Tumpang tindih: dontriskit, f/prompts.chat.
- **Adopsi: REFERENSI** → modul tujuan: anatomi system prompt. Alasan: MIT atas koleksi tidak membersihkan provenans prompt pihak ketiga; referensi saja.

### dontriskit/awesome-ai-system-prompts
- URL: https://github.com/dontriskit/awesome-ai-system-prompts · Stars (parent): 6321 · Status: aktif
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Pola system prompt agentik: role/scope, instruksi terstruktur, tool-use guidelines, reasoning/planning, konteks lingkungan, safety/alignment.
- **Diambil (prompting):** Kerangka pola system prompt agentik dibangun ulang jadi template+validator.
- **Ditinggalkan (non-prompting):** Contoh prompt mentah per produk.
- Tumpang tindih: 0xeb, awesome-copilot, wshobson.
- **Adopsi: MODUL** → modul tujuan: system-prompt-patterns. Alasan: MIT; pola (bukan isi) yang bernilai dan dapat digeneralisasi.

### danielmiessler/fabric
- URL: https://github.com/danielmiessler/fabric · Stars (parent): 44872 · Status: aktif
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Framework pola prompt modular ('patterns') yang dikomposisikan seperti pipa Unix: extract, summarize, analyze, dsb.
- **Diambil (prompting):** Konsep pattern sebagai unit prompt bernama+terkomposisi, skema pattern, chaining pattern.
- **Ditinggalkan (non-prompting):** Binary Go, installer, integrasi shell/YouTube.
- Tumpang tindih: f/prompts.chat (katalog), promptsource (template).
- **Adopsi: MODUL** → modul tujuan: pattern-library (prompt modular). Alasan: MIT; model komposisi pattern = inti skill prompting.

### bigscience-workshop/promptsource
- URL: https://github.com/bigscience-workshop/promptsource · Stars (parent): 3046 · Status: stale (push 2023-10)
- Lisensi (dari berkas): Apache-2.0 (LICENSE)
- Fungsi inti & teknik khas: Toolkit membuat/berbagi template prompt untuk dataset NLP (basis FLAN/T0), Jinja template + metadata.
- **Diambil (prompting):** Pelajaran skema template+metadata+versi sebagai referensi desain registry prompt.
- **Ditinggalkan (non-prompting):** Kode dataset/HF, UI lama.
- Tumpang tindih: fabric, f/prompts.chat.
- **Adopsi: REFERENSI** → modul tujuan: skema template dataset. Alasan: Stale; skema registry modern diambil dari fabric/prompts.chat/langfuse.


## Kategori: agent/skill

### github/awesome-copilot
- URL: https://github.com/github/awesome-copilot · Stars (parent): 41892 · Status: aktif
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Koleksi custom agents, instructions, skills, hooks, workflows, plugins Copilot.
- **Diambil (prompting):** Pola file instruksi (scope, konvensi, larangan) sebagai referensi format instruksi agent.
- **Ditinggalkan (non-prompting):** Plugin/hooks/workflow Copilot-spesifik, situs.
- Tumpang tindih: wshobson, anthropics/skills.
- **Adopsi: REFERENSI** → modul tujuan: pola instruksi coding-agent. Alasan: Koleksi komunitas heterogen; format skill kanonik dari anthropics/skills.

### anthropics/skills
- URL: https://github.com/anthropics/skills · Stars (parent): 205182 · Status: aktif
- Lisensi (dari berkas): Tanpa LICENSE root; README: banyak skill Apache-2.0; terverifikasi berkas skills/docx/LICENSE.txt & skills/skill-creator/LICENSE.txt = Apache-2.0 per-skill
- Fungsi inti & teknik khas: Skill = folder instruksi+script+resource dimuat dinamis; SKILL.md metadata+instruksi, skill sets, partner skills.
- **Diambil (prompting):** Format SKILL.md, progressive disclosure, pemisahan instruksi/resource — dibangun ulang; isi skill hanya bila LICENSE per-skill terverifikasi.
- **Ditinggalkan (non-prompting):** Skill dokumen docx/pdf/pptx/xlsx, script produksi Anthropic.
- Tumpang tindih: awesome-copilot, wshobson, hermes-agent.
- **Adopsi: MODUL** → modul tujuan: skill-format (SKILL.md + progressive disclosure). Alasan: Format skill adalah wadah akhir toolkit; lisensi wajib cek per berkas, bukan asumsi root.

### wshobson/agents
- URL: https://github.com/wshobson/agents · Stars (parent): >=1000* · Status: aktif
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Plugin, agents, skills multi-harness (Claude Code/Codex/Cursor), quality evaluation, verified workflows (berbayar).
- **Diambil (prompting):** Pola organisasi agent/skill + ide judge deterministik sebagai referensi.
- **Ditinggalkan (non-prompting):** Isi agent mentah, produk Verified berbayar, installer.
- Tumpang tindih: awesome-copilot, anthropics/skills.
- **Adopsi: REFERENSI** → modul tujuan: pola plugin/agent multi-harness. Alasan: Tumpang format; nilai tambah = evaluasi kualitas, cukup referensi.

### microsoft/ai-agents-for-beginners
- URL: https://github.com/microsoft/ai-agents-for-beginners · Stars (parent): >=1000* · Status: aktif
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Kursus agent: design patterns, tool use, planning, multi-agent, memory, trustworthiness.
- **Diambil (prompting):** Pola prompting planning/tool-use/memory sebagai referensi kurikulum.
- **Ditinggalkan (non-prompting):** Framework agent, lesson non-prompting, terjemahan.
- Tumpang tindih: genai-for-beginners, semantic-kernel.
- **Adopsi: REFERENSI** → modul tujuan: pola prompting agent dasar. Alasan: Kursus dasar; teknik agentik lebih dalam di dontriskit/ToT/DSPy.

### NousResearch/hermes-agent
- URL: https://github.com/NousResearch/hermes-agent · Stars (parent): >=1000* · Status: aktif
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Agent self-improving: membuat skill dari pengalaman, memperbaiki saat dipakai, memori persisten, pencarian percakapan lama.
- **Diambil (prompting):** Pelajaran loop distilasi pengalaman->skill + nudge memori sebagai referensi desain pembelajaran prompt.
- **Ditinggalkan (non-prompting):** Runtime agent, CLI/messaging, installer, portal.
- Tumpang tindih: anthropics/skills (format), gepa (self-improvement).
- **Adopsi: REFERENSI** → modul tujuan: skill-distillation loop. Alasan: Runtime non-prompting; loop-nya referensi, optimizer formal dari GEPA/DSPy.


## Kategori: reasoning/structured

### princeton-nlp/tree-of-thought-llm
- URL: https://github.com/princeton-nlp/tree-of-thought-llm · Stars (parent): 6094 · Status: push 2025-01 (paper code)
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Implementasi resmi Tree of Thoughts: generate-evaluate-search atas thought, BFS/DFS, value/vote evaluator prompt.
- **Diambil (prompting):** Algoritme ToT + pola prompt generator/evaluator dibangun ulang generik.
- **Ditinggalkan (non-prompting):** Kode eksperimen Game24/crossword, output paper.
- Tumpang tindih: kyegomez (implementasi turunan), dair-ai (deskripsi).
- **Adopsi: MODUL** → modul tujuan: reasoning-search (ToT). Alasan: MIT; teknik reasoning-search inti, sumber primer.

### kyegomez/tree-of-thoughts
- URL: https://github.com/kyegomez/tree-of-thoughts · Stars (parent): 4594 · Status: aktif
- Lisensi (dari berkas): Apache-2.0 (LICENSE)
- Fungsi inti & teknik khas: Implementasi ToT ala Swarms: expert step-by-step, collaborative experts, konfigurasi search.
- **Diambil (prompting):** Varian prompt expert-kolaboratif sebagai referensi pembanding ToT.
- **Ditinggalkan (non-prompting):** Framework Swarms, packaging.
- Tumpang tindih: princeton-nlp (primer).
- **Adopsi: REFERENSI** → modul tujuan: varian prompt ToT. Alasan: Turunan; primer MIT lebih bersih diadopsi.

### guidance-ai/guidance
- URL: https://github.com/guidance-ai/guidance · Stars (parent): >=1000* · Status: aktif
- Lisensi (dari berkas): MIT (LICENSE.md)
- Fungsi inti & teknik khas: Paradigma pemrograman steering LM: grammar regex/CFG constrained generation, interleave control/tool, hemat token (prefix caching internal).
- **Diambil (prompting):** Antarmuka grammar/constraint dalam IR + adapter opsional ke Guidance; pelajaran token-healing/prefix.
- **Ditinggalkan (non-prompting):** Runtime model, backend llama.cpp/API.
- Tumpang tindih: outlines, lmql (structured); sglang (cache).
- **Adopsi: ADAPTER** → modul tujuan: structured-generation adapter. Alasan: Constrained decoding butuh runtime; toolkit cukup spesifikasi+adapter.

### eth-sri/lmql
- URL: https://github.com/eth-sri/lmql · Stars (parent): >=1000* · Status: relatif stale
- Lisensi (dari berkas): Apache-2.0 (LICENSE)
- Fungsi inti & teknik khas: Bahasa query LM superset Python: constraint, distribusi, optimasi query/decode.
- **Diambil (prompting):** Pelajaran DSL deklaratif prompt+constraint sebagai referensi desain IR.
- **Ditinggalkan (non-prompting):** Interpreter/runtime LMQL.
- Tumpang tindih: guidance, outlines.
- **Adopsi: REFERENSI** → modul tujuan: DSL prompt deklaratif. Alasan: DSL penuh di luar scope skill; IR kita menyerap pelajarannya.

### dottxt-ai/outlines
- URL: https://github.com/dottxt-ai/outlines · Stars (parent): 16038 · Status: aktif
- Lisensi (dari berkas): Apache-2.0 (LICENSE)
- Fungsi inti & teknik khas: Structured generation: JSON schema/regex/CFG, klasifikasi terkendali, batch extraction; dipakai vLLM dkk.
- **Diambil (prompting):** Skema output terstruktur di IR + adapter Outlines opsional.
- **Ditinggalkan (non-prompting):** Engine decoding, integrasi model.
- Tumpang tindih: guidance, guardrails (validasi).
- **Adopsi: ADAPTER** → modul tujuan: structured-output adapter. Alasan: Standar de-facto structured output; dependensi tidak dibundel.


## Kategori: framework

### langchain-ai/langchain
- URL: https://github.com/langchain-ai/langchain · Stars (parent): >=1000* · Status: aktif (cabang master)
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Framework agent/LLM app: prompt template, chain, agent, integrasi raksasa.
- **Diambil (prompting):** Hanya permukaan prompting: template variable, few-shot selector, output parser — via adapter/kompatibilitas format.
- **Ditinggalkan (non-prompting):** Seluruh framework, integrasi, Deep Agents, LangGraph.
- Tumpang tindih: semantic-kernel, llama_index, haystack.
- **Adopsi: ADAPTER** → modul tujuan: prompt-template adapter. Alasan: Framework aplikasi = non-prompting; kompatibilitas template cukup.

### microsoft/semantic-kernel
- URL: https://github.com/microsoft/semantic-kernel · Stars (parent): >=1000* · Status: digantikan Microsoft Agent Framework (README)
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: SDK orkestrasi: kernel, plugin semantik, function calling, planner, prompt template Handlebars.
- **Diambil (prompting):** Pelajaran plugin-as-prompt + template function sebagai referensi historis.
- **Ditinggalkan (non-prompting):** SDK .NET/Python/Java, planner runtime.
- Tumpang tindih: langchain, ai-agents-for-beginners.
- **Adopsi: REFERENSI** → modul tujuan: plugin/function prompting. Alasan: Superseded; tidak membangun di atas fondasi pensiun.


## Kategori: optimizer

### stanfordnlp/dspy
- URL: https://github.com/stanfordnlp/dspy · Stars (parent): 39398 · Status: aktif
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Programming-not-prompting: Signature, Module, teleprompter/optimizer (BootstrapFewShot, MIPRO), optimasi prompt+weight.
- **Diambil (prompting):** Konsep signature deklaratif, kompilasi modul, bootstrap few-shot, optimasi metrik — dibangun ulang sebagai inti optimization engine.
- **Ditinggalkan (non-prompting):** Runtime LM, integrasi provider, weight optimization/fine-tune.
- Tumpang tindih: gepa (integrasi DSPy), AdalFlow, PromptWizard.
- **Adopsi: MODUL** → modul tujuan: program-optimizer (signature/module). Alasan: MIT; paradigma optimizer paling matang.

### gepa-ai/gepa
- URL: https://github.com/gepa-ai/gepa · Stars (parent): 7719 · Status: aktif
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Genetic-Pareto: optimasi parameter teks via refleksi LLM + evolutionary search Pareto; adapter DSPy/anything; skill agent.
- **Diambil (prompting):** Refleksi bahasa alami atas kegagalan + seleksi Pareto multi-objektif dibangun ulang.
- **Ditinggalkan (non-prompting):** Integrasi benchmark spesifik, kode eksperimen.
- Tumpang tindih: dspy, textgrad, PromptWizard.
- **Adopsi: MODUL** → modul tujuan: reflective-pareto-optimizer. Alasan: MIT; Pareto selector = jawaban konflik multi-metrik.

### zou-group/textgrad
- URL: https://github.com/zou-group/textgrad · Stars (parent): 3811 · Status: push 2025-07
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Automatic differentiation via text: TextLoss, backward textual gradient, TGD optimizer untuk prompt/kode/solusi.
- **Diambil (prompting):** Gradien tekstual + loss bahasa alami sebagai strategi optimizer.
- **Ditinggalkan (non-prompting):** Engine lama (deprecated per README), contoh notebook.
- Tumpang tindih: gepa (refleksi), AdalFlow (auto-diff).
- **Adopsi: MODUL** → modul tujuan: textual-gradient-optimizer. Alasan: MIT; keluarga optimizer berbeda (gradient-like).

### microsoft/PromptWizard
- URL: https://github.com/microsoft/PromptWizard · Stars (parent): 4036 · Status: push 2025-10
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Discrete prompt optimization task-aware: LLM generate-critique-refine instruksi+contoh sintetik, iterasi self-evolving.
- **Diambil (prompting):** Loop critique-refine + sintesis contoh + seleksi instruksi dibangun ulang.
- **Ditinggalkan (non-prompting):** Dataset benchmark, konfigurasi eksperimen.
- Tumpang tindih: dspy/MIPRO, gepa, textgrad.
- **Adopsi: MODUL** → modul tujuan: self-evolving-optimizer. Alasan: MIT; kuat untuk optimasi tanpa dataset besar.

### SylphAI-Inc/AdalFlow
- URL: https://github.com/SylphAI-Inc/AdalFlow · Stars (parent): >=1000* · Status: aktif
- Lisensi (dari berkas): MIT (LICENSE.md)
- Fungsi inti & teknik khas: Library PyTorch-like: build+auto-optimize LM workflow (chatbot/RAG/agent), trainer/optimizer, gradien tekstual.
- **Diambil (prompting):** Adapter opsional strategi auto-diff; pelajaran API trainer.
- **Ditinggalkan (non-prompting):** Framework workflow, retriever, CLI agent.
- Tumpang tindih: dspy, textgrad.
- **Adopsi: ADAPTER** → modul tujuan: auto-diff optimizer adapter. Alasan: Tumpang DSPy/TextGrad; adapter menjaga pilihan tanpa bundel.

### microsoft/promptflow
- URL: https://github.com/microsoft/promptflow · Stars (parent): 11284 · Status: PENSIUN: Foundry/Azure ML retired 20 Apr 2027, tidak direkomendasikan pengembangan baru (README)
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Flow LLM visual: DAG prompt node, evaluasi, deployment Azure.
- **Diambil (prompting):** Tidak diadopsi; konsep flow/eval diambil dari promptfoo/langfuse.
- **Ditinggalkan (non-prompting):** Runtime, container image (tanpa update keamanan), Azure.
- Tumpang tindih: langfuse, promptfoo.
- **Adopsi: KARANTINA** → modul tujuan: -. Alasan: Retirement resmi + image tanpa patch; fondasi mati.


## Kategori: RAG

### NirDiamant/RAG_Techniques
- URL: https://github.com/NirDiamant/RAG_Techniques · Stars (parent): >=1000* · Status: aktif
- Lisensi (dari berkas): Custom License non-komersial (LICENSE) + atribusi
- Fungsi inti & teknik khas: Katalog teknik RAG: foundational, query enhancement, context enrichment, advanced retrieval, iterative/adaptive.
- **Diambil (prompting):** Tidak diadopsi dari repo ini; teknik generik (query rewrite/HyDE/rerank-prompt) diambil dari literatur primer via promptslab.
- **Ditinggalkan (non-prompting):** Notebook teknik, promosi buku.
- Tumpang tindih: rag-from-scratch, llama_index.
- **Adopsi: KARANTINA** → modul tujuan: -. Alasan: Lisensi custom NC; ide generik tersedia dari sumber primer bersih.

### langchain-ai/rag-from-scratch
- URL: https://github.com/langchain-ai/rag-from-scratch · Stars (parent): >=1000* · Status: notebook kursus
- Lisensi (dari berkas): TIDAK TERDETEKSI: tidak ada berkas LICENSE di root main/master (diperiksa)
- Fungsi inti & teknik khas: Notebook RAG from scratch: indexing, retrieval, generation, query translation, routing, refinement.
- **Diambil (prompting):** Tidak diadopsi sampai lisensi jelas; pola query-translation dari literatur primer.
- **Ditinggalkan (non-prompting):** Notebook, video playlist.
- Tumpang tindih: NirDiamant, langchain.
- **Adopsi: KARANTINA** → modul tujuan: -. Alasan: Tanpa lisensi = semua hak dilindungi; karantina wajib.

### run-llama/llama_index
- URL: https://github.com/run-llama/llama_index · Stars (parent): 53175 · Status: aktif
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Framework data/RAG: query engine, response synthesizer prompt, node postprocessor; fokus kini document parsing agent.
- **Diambil (prompting):** Template prompt sintesis/query + adapter opsional; pola grounding/sitasi.
- **Ditinggalkan (non-prompting):** Engine indeks, parser dokumen, integrasi store.
- Tumpang tindih: haystack, ragflow, langchain.
- **Adopsi: ADAPTER** → modul tujuan: rag-prompt adapter. Alasan: Engine RAG non-prompting; permukaan prompt saja.

### deepset-ai/haystack
- URL: https://github.com/deepset-ai/haystack · Stars (parent): >=1000* · Status: aktif
- Lisensi (dari berkas): Apache-2.0 (LICENSE)
- Fungsi inti & teknik khas: Framework pipeline NLP/RAG: PromptBuilder, retriever, generator, evaluator component.
- **Diambil (prompting):** Pola PromptBuilder deklaratif + adapter pipeline opsional.
- **Ditinggalkan (non-prompting):** Pipeline runtime, enterprise platform, store.
- Tumpang tindih: llama_index, ragflow.
- **Adopsi: ADAPTER** → modul tujuan: rag-prompt adapter. Alasan: Sama: adapter permukaan prompting.

### infiniflow/ragflow
- URL: https://github.com/infiniflow/ragflow · Stars (parent): >=1000* · Status: aktif
- Lisensi (dari berkas): Apache-2.0 (LICENSE)
- Fungsi inti & teknik khas: Mesin RAG: template-based chunking, knowledge compilation, agentic retrieval, grounded citations.
- **Diambil (prompting):** Pelajaran prompt sitasi ter-grounding + template chunking sebagai referensi.
- **Ditinggalkan (non-prompting):** Mesin RAG, deployment, UI, OCR/parser.
- Tumpang tindih: llama_index, haystack.
- **Adopsi: REFERENSI** → modul tujuan: grounding/citation prompting. Alasan: Produk utuh non-prompting; pelajaran sitasi cukup.


## Kategori: evaluasi/keamanan

### promptfoo/promptfoo
- URL: https://github.com/promptfoo/promptfoo · Stars (parent): 28077 · Status: aktif; kini bagian OpenAI, tetap MIT (README)
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: CLI/library eval & red-teaming LLM: test case YAML, assertions (deterministik+model-graded), matrix provider/prompt, serangan injeksi/jailbreak.
- **Diambil (prompting):** Model test-case/assertion/matrix + redteam prompt suite dibangun ulang sebagai evaluation engine.
- **Ditinggalkan (non-prompting):** CLI utuh, UI, integrasi provider.
- Tumpang tindih: deepeval, garak, PyRIT.
- **Adopsi: MODUL** → modul tujuan: prompt-eval + redteam-config. Alasan: MIT; standar eval prompt paling praktis.

### confident-ai/deepeval
- URL: https://github.com/confident-ai/deepeval · Stars (parent): >=1000* · Status: aktif
- Lisensi (dari berkas): Apache-2.0 (LICENSE.md)
- Fungsi inti & teknik khas: Framework eval LLM ala pytest: metrik G-Eval, RAGAS-style, agent trajectory, traceability.
- **Diambil (prompting):** Prompt judge/metrik sebagai adapter; pelajaran rubrik G-Eval.
- **Ditinggalkan (non-prompting):** Platform Confident AI, tracing SaaS.
- Tumpang tindih: promptfoo, langfuse.
- **Adopsi: ADAPTER** → modul tujuan: judge-metric adapter. Alasan: Metrik judge bernilai; framework tidak dibundel.

### EleutherAI/lm-evaluation-harness
- URL: https://github.com/EleutherAI/lm-evaluation-harness · Stars (parent): 14606 · Status: aktif
- Lisensi (dari berkas): MIT (LICENSE.md)
- Fungsi inti & teknik khas: Harness benchmark LM: task YAML, few-shot format, filter/metrik, backend HF/vLLM.
- **Diambil (prompting):** Pelajaran format prompt benchmark + normalisasi jawaban sebagai referensi holdout.
- **Ditinggalkan (non-prompting):** Backend model, task dataset mentah.
- Tumpang tindih: promptbench, AgentBench.
- **Adopsi: REFERENSI** → modul tujuan: benchmark prompt format. Alasan: Benchmark model, bukan optimasi prompt; referensi metodologi.

### microsoftarchive/promptbench
- URL: https://github.com/microsoftarchive/promptbench · Stars (parent): 2817 · Status: ARSIP (org microsoftarchive; archived=true metadata parent)
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Library evaluasi LM: dataset, prompt engineering, adversarial attacks (perturbasi prompt), leaderboard.
- **Diambil (prompting):** Tidak diadopsi; perturbasi adversarial diambil dari garak/PyRIT/agentdojo aktif.
- **Ditinggalkan (non-prompting):** Seluruh library arsip.
- Tumpang tindih: lm-evaluation-harness, garak.
- **Adopsi: KARANTINA** → modul tujuan: -. Alasan: Arsip; pengganti aktif tersedia.

### THUDM/AgentBench
- URL: https://github.com/THUDM/AgentBench · Stars (parent): >=1000* · Status: aktif (FC version)
- Lisensi (dari berkas): Apache-2.0 (LICENSE)
- Fungsi inti & teknik khas: Benchmark LLM-as-agent multi-environment (OS, DB, web, game), versi function-calling.
- **Diambil (prompting):** Pelajaran desain tugas agent + prompt environment sebagai referensi eval agentik.
- **Ditinggalkan (non-prompting):** Environment benchmark, leaderboard, AgentRL.
- Tumpang tindih: agentdojo, lm-eval.
- **Adopsi: REFERENSI** → modul tujuan: agent-task prompting benchmark. Alasan: Benchmark, bukan toolkit prompt; referensi.

### ethz-spylab/agentdojo
- URL: https://github.com/ethz-spylab/agentdojo · Stars (parent): 1103 · Status: aktif
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Environment dinamis evaluasi prompt injection pada agent tool-use: serangan, pertahanan, utility vs security.
- **Diambil (prompting):** Suite skenario injeksi + pola pertahanan prompt (spotlighting, instruksi hierarki) dibangun ulang.
- **Ditinggalkan (non-prompting):** Environment benchmark spesifik, data tugas.
- Tumpang tindih: garak, PyRIT, promptfoo redteam.
- **Adopsi: MODUL** → modul tujuan: injection-eval + defense-patterns. Alasan: MIT; satu-satunya fokus injeksi agentik primer.

### NVIDIA/garak
- URL: https://github.com/NVIDIA/garak · Stars (parent): >=1000* · Status: aktif
- Lisensi (dari berkas): Apache-2.0 (LICENSE)
- Fungsi inti & teknik khas: Scanner kerentanan LLM: 190+ probe (injection, jailbreak, leakage, hallucination, toxicity), detector, generator.
- **Diambil (prompting):** Taksonomi probe sebagai checklist security gate + adapter menjalankan garak.
- **Ditinggalkan (non-prompting):** Scanner utuh, probe mentah massal.
- Tumpang tindih: PyRIT, promptfoo.
- **Adopsi: ADAPTER** → modul tujuan: vulnerability-probe adapter. Alasan: Probe library besar; adapter, bukan salin.

### microsoft/PyRIT
- URL: https://github.com/microsoft/PyRIT · Stars (parent): >=1000* · Status: aktif
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Toolkit red-teaming: orchestrator serangan multi-turn, converter (encoding/obfuscation), scorer.
- **Diambil (prompting):** Pola converter/scorer + adapter orkestrasi serangan.
- **Ditinggalkan (non-prompting):** Framework utuh, integrasi target.
- Tumpang tindih: garak, promptfoo.
- **Adopsi: ADAPTER** → modul tujuan: redteam-orchestration adapter. Alasan: Orkestrasi serangan = adapter keamanan.

### guardrails-ai/guardrails
- URL: https://github.com/guardrails-ai/guardrails · Stars (parent): >=1000* · Status: aktif
- Lisensi (dari berkas): Apache-2.0 (LICENSE)
- Fungsi inti & teknik khas: Guard input/output: validator Hub, structured data generation, reask/fix prompt saat validasi gagal.
- **Diambil (prompting):** Pola reask/repair prompt + adapter validator.
- **Ditinggalkan (non-prompting):** Server guardrails, Hub validator mentah.
- Tumpang tindih: outlines (structured), deepeval.
- **Adopsi: ADAPTER** → modul tujuan: output-guard adapter. Alasan: Validasi runtime; pola repair masuk modul, engine adapter.

### langfuse/langfuse
- URL: https://github.com/langfuse/langfuse · Stars (parent): 38291 · Status: aktif
- Lisensi (dari berkas): MIT inti; direktori ee/ lisensi terpisah ee/LICENSE (LICENSE root); © ClickHouse
- Fungsi inti & teknik khas: Platform observability+evals: tracing, prompt management/versioning, dataset, evaluasi.
- **Diambil (prompting):** Model registry prompt berversi + label deployment sebagai adapter release manager; ee/ TIDAK disentuh.
- **Ditinggalkan (non-prompting):** Platform web/worker, ClickHouse, fitur ee/.
- Tumpang tindih: promptfoo (eval), promptflow (pensiun).
- **Adopsi: ADAPTER** → modul tujuan: prompt-registry/versioning adapter. Alasan: MIT inti bersih; platform non-prompting, adapter saja.


## Kategori: efisiensi/cache

### microsoft/LLMLingua
- URL: https://github.com/microsoft/LLMLingua · Stars (parent): 6970 · Status: aktif
- Lisensi (dari berkas): MIT (LICENSE)
- Fungsi inti & teknik khas: Kompresi prompt: LLMLingua (perplexity token pruning), LongLLMLingua (reorder+kompresi konteks panjang), LLMLingua-2 (klasifikasi token), SCBench KV-cache.
- **Diambil (prompting):** Strategi kompresi instruksi/konteks + pengukuran rasio vs kualitas dibangun ulang (heuristik+antarmuka model kecil).
- **Ditinggalkan (non-prompting):** Model kompresi terlatih, kode GPU/quantization.
- Tumpang tindih: sglang (cache), claude-cookbooks (caching).
- **Adopsi: MODUL** → modul tujuan: prompt-compression. Alasan: MIT; satu-satunya kompresi prompt primer.

### sgl-project/sglang
- URL: https://github.com/sgl-project/sglang · Stars (parent): >=1000* · Status: aktif
- Lisensi (dari berkas): Apache-2.0 (LICENSE)
- Fungsi inti & teknik khas: Framework inference cepat: RadixAttention prefix KV-cache reuse, structured output, agentic workload.
- **Diambil (prompting):** Pelajaran cache-friendly prompting: prefix bersama, urutan stabil->volatil, reuse antar-request.
- **Ditinggalkan (non-prompting):** Engine serving, kernel, diffusion, RL rollout.
- Tumpang tindih: LLMLingua, guidance (prefix).
- **Adopsi: REFERENSI** → modul tujuan: prefix-cache prompting. Alasan: Serving murni non-prompting; prinsip cache-nya referensi desain tier.


## Sintesis konflik antar-teknik

1. **Prompt eksplisit vs program deklaratif.** Koleksi/panduan (prompts.chat, fabric, dair-ai) memperlakukan prompt sebagai teks artefak; DSPy/AdalFlow memperlakukannya sebagai parameter program terkompilasi. Resolusi: canonical IR menyimpan keduanya — teks hasil kompilasi selalu dapat diekspor/diaudit sebagai prompt eksplisit (jangan jadi kotak hitam), signature deklaratif adalah sumbernya.
2. **Optimizer saling bersaing.** GEPA (refleksi+Pareto), TextGrad (gradien tekstual), PromptWizard (critique-refine+sintetik), DSPy/MIPRO (bootstrap+Bayesian) mengklaim keunggulan di rezim berbeda (ukuran dataset, biaya rollout, multi-objektif). Tidak ada pemenang universal: optimization engine = multi-strategy dengan router berdasarkan anggaran evaluasi & ketersediaan label; Pareto selector (GEPA) menjadi penilai akhir bersama.
3. **Kompresi vs cache.** LLMLingua memangkas token (mengubah teks -> membatalkan prefix cache), sedangkan cache-friendly prompting (claude-cookbooks, sglang RadixAttention) menuntut prefix byte-stabil. Konflik nyata: kompresi hanya boleh menyentuh tier volatile/context, tidak pernah tier stable; atau kompresi dilakukan sekali lalu hasilnya dibekukan sebagai prefix baru berversi.
4. **Reasoning mahal vs efisiensi.** ToT/self-consistency/ReAct menaikkan kualitas dengan melipatgandakan panggilan; metrik efisiensi menuntut sebaliknya. Resolusi: reasoning-search hanya diaktifkan router bila task profiler menandai kesulitan tinggi, dengan anggaran token eksplisit dan cost-per-successful-task sebagai metrik, bukan cost-per-call.
5. **Structured output: constraint vs validasi vs prompt.** Outlines/Guidance menjamin sintaks di decoding, Guardrails memvalidasi+reask sesudahnya, prompt murni hanya meminta. Ketiganya beda jaminan & portabilitas: IR menyatakan skema sekali; compiler memilih jalur terkuat yang didukung provider, fallback reask-repair.
6. **Keamanan vs optimasi.** Optimizer yang memaksimalkan skor dapat mengikis instruksi keamanan (prompt injection defense, hierarki instruksi) karena tidak ada di fungsi objektif. Resolusi: security invariants sebagai constraint keras di luar objektif (kandidat yang melanggar ditolak sebelum scoring), suite agentdojo/garak/PyRIT sebagai gate, bukan sekadar metrik.
7. **Judge LLM vs assertion deterministik.** DeepEval/promptfoo model-graded fleksibel tetapi bias & mahal; assertion deterministik murah tetapi sempit. Resolusi berlapis: deterministik dulu, judge hanya untuk dimensi semantik, kalibrasi judge terhadap label manusia + holdout anti-overfitting.
8. **Koleksi prompt vs kurasi.** CC0 prompts.chat legal disalin, tetapi kualitas heterogen dan persona-prompt gaya lama sering kontraproduktif di model modern. Katalog harus melewati evaluation engine sebelum masuk; yang disimpan adalah pola teruji, bukan volume.
9. **Format skill vs portabilitas.** anthropics/skills (SKILL.md), awesome-copilot (instructions/agents), wshobson (multi-harness) beda format. Toolkit memakai satu format kanonik (SKILL.md + progressive disclosure) dan compiler mengekspor ke format harness lain.
10. **RAG prompting vs RAG engine.** Teknik query-enhancement/grounding adalah prompting; indexing/retrieval/serving bukan. Batas tegas: toolkit menghasilkan prompt query-rewrite, context-assembly, dan sitasi; retriever adalah adapter eksternal.

## Arsitektur 1 repo gabungan yang direkomendasikan (murni prompting)

Mengikuti rancangan ChatGPT evaluator, disaring penajaman SALSA (tanpa serving/RAG-engine/framework aplikasi):

```
intake/task-profiler
  -> parser + canonical IR (signature, variabel, skema output, tier cache, security invariants)
  -> technique router (katalog dair-ai: zero/few-shot, CoT, ToT, ReAct, PAL, self-consistency...)
  -> prompt compiler (system-prompt patterns, pattern-library, skill-format SKILL.md,
                      structured-output spec, cache tier stable/context/volatile)
  -> optimization engine multi-strategy
       DSPy-style bootstrap/MIPRO | GEPA reflective-Pareto | TextGrad textual-gradient
       PromptWizard critique-refine | evolutionary baseline
  -> evaluation engine (promptfoo-style test/assertion/matrix, judge terkalibrasi, holdout)
  -> security gate (agentdojo injection suite, garak/PyRIT adapter, invariants keras)
  -> efficiency/cache optimizer (LLMLingua-style compression tier volatile saja,
       prefix-stabil, ukur cached tokens + cost per successful task)
  -> Pareto candidate selector (6 dimensi)
  -> release manager (registry prompt berversi ala langfuse-core, label, rollback, changelog)
Adapters opsional (tidak dibundel): guidance, outlines, langchain-template, AdalFlow,
  llama_index/haystack RAG-prompt, deepeval, garak, PyRIT, guardrails, langfuse.
```

Metrik 6 dimensi (ChatGPT): quality, reasoning/RAG-grounding, security, efficiency (token+cache+cost/success), robustness (perturbasi/parafrase), statistical reliability (CI, holdout, anti-overfitting). Kandidat hanya rilis bila lulus security gate + tidak regresi holdout + Pareto-optimal atau dipilih manusia dengan alasan tercatat.

Modul inti dari 14 repo MODUL: technique-catalog/router, cache-friendly+tool-use prompting, prompt-catalog CC0 terkurasi, system-prompt-patterns, pattern-library, skill-format, reasoning-search ToT, 4 optimizer (DSPy/GEPA/TextGrad/PromptWizard), prompt-eval/redteam, injection-eval/defense, prompt-compression. Semua dibangun ulang orisinal; atribusi lisensi MIT/Apache/CC0 dipertahankan di NOTICE.

## Temuan lisensi & status penting

- **Non-komersial (KARANTINA):** trigaten/Learn_Prompting CC BY-NC-SA 4.0; anthropics/courses CC BY-NC 4.0 (+arsip); snwfdhmp CC BY-NC 4.0; NirDiamant/RAG_Techniques custom non-commercial + atribusi.
- **Tanpa lisensi (KARANTINA):** langchain-ai/rag-from-scratch — tidak ada berkas LICENSE di root main/master yang diperiksa.
- **f/prompts.chat ganda terverifikasi dari berkas:** LICENSE menjelaskan kode+konten situs MIT (LICENSE-MIT), konten prompt/data CC0 1.0 (LICENSE-CC0, teks CC0 terverifikasi); ragu -> MIT. Perlakukan prompt CC0 boleh dipakai dengan kurasi+atribusi sukarela; kode situs tidak diambil.
- **anthropics/skills tanpa LICENSE root:** README menyatakan banyak skill Apache-2.0; terverifikasi per-skill skills/docx/LICENSE.txt dan skills/skill-creator/LICENSE.txt = Apache-2.0. Aturan: cek LICENSE per skill sebelum memakai isi; format SKILL.md dibangun ulang.
- **langfuse/langfuse:** LICENSE root = MIT untuk inti, direktori ee/ lisensi terpisah (ee/LICENSE) — adapter hanya ke permukaan inti/API, ee/ tidak disentuh. Copyright kini ClickHouse, Inc.
- **Arsip/pensiun:** anthropics/courses arsip; microsoftarchive/promptbench arsip (archived=true); microsoft/promptflow pensiun 20 Apr 2027 + container tanpa update keamanan (README); microsoft/semantic-kernel digantikan Microsoft Agent Framework (README) -> REFERENSI.
- **promptfoo** kini bagian OpenAI tetapi tetap MIT/open-source (README).
- Lisensi bersih dominan: MIT (mayoritas) dan Apache-2.0 (promptslab, promptsource, kyegomez, lmql, outlines, haystack, ragflow, deepeval, AgentBench, garak, guardrails, sglang) — kompatibel dengan atribusi/NOTICE.
- **Belum terverifikasi eksplisit:** angka stars persis untuk repo bertanda `>=1000*`; lisensi per-skill anthropics/skills selain 2 sampel; isi ee/LICENSE langfuse (sengaja tidak diadopsi). README+LICENSE 48/48 berhasil diambil; tidak ada 429 pada jalur raw (konektor GitHub sempat rate-limit dan file-read-nya hanya stub, lalu diganti raw sesuai tugas).
