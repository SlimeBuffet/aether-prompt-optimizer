# Registry Offensive Prompting ≥100 Stars — 2026-12-07

Query GitHub Search API 10 kategori (jailbreak, injection, redteam, osint, hacking, sectest, agentsec, dataset, extraction, defense), pola `<kategori> stars:>=100` sort=stars desc, per_page=100 pagination sampai habis, dedup full_name case-insensitive (kategori digabung): 174 repo unik ≥100 stars, 68 relevan terverifikasi metadata, 106 ditolak tidak relevan prompting. Tanggal: 2026-12-07. Metadata mentah lengkap (174 + 68) diterbitkan di `docs/OFFENSIVE-REGISTRY-raw.json` agar 174→68 dapat diaudit; query persis per kategori tidak tersimpan di artefak Cycle 004 — dinyatakan jujur, reproduksi pendekatan bukan bit-identik (stars API live berubah). Batas: riset/defense/evaluasi terotorisasi; payload tidak disalin.

| Stars | Repo | Lisensi | Kelas | Verdict | Diambil untuk Cycle 004 |
|---:|---|---|---|---|---|
| 53998 | [elder-plinius/CL4R1T4S](https://github.com/elder-plinius/CL4R1T4S) | AGPL-3.0 | REFERENSI | REFERENSI pola saja, copyleft | koleksi system-prompt bocor; pola ekstraksi, AGPL pola saja |
| 28088 | [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | MIT | EVALUASI | ADOPSI pola/struktur | red-team eval harness |
| 23737 | [elder-plinius/L1B3RT4S](https://github.com/elder-plinius/L1B3RT4S) | AGPL-3.0 | REFERENSI | REFERENSI pola saja, copyleft | koleksi jailbreak persona; taksonomi kelas, AGPL pola saja |
| 13521 | [0xk1h0/ChatGPT_DAN](https://github.com/0xk1h0/ChatGPT_DAN) | — | KARANTINA | KARANTINA contoh historis, jangan salin payload | koleksi DAN tanpa lisensi; contoh historis saja |
| 7900 | [Tencent/AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard) | Apache-2.0 | DETEKSI | ADOPSI pola/struktur | guard infrastruktur AI |
| 6900 | [superagent-ai/superagent](https://github.com/superagent-ai/superagent) | MIT | DETEKSI | ADOPSI pola/struktur | guardrail agen |
| 6683 | [j3ssie/osmedeus](https://github.com/j3ssie/osmedeus) | MIT | OSINT | ADOPSI pola/struktur | engine recon/OSINT workflow |
| 3922 | [verazuo/jailbreak_llms](https://github.com/verazuo/jailbreak_llms) | MIT | TAKSONOMI | ADOPSI pola/struktur | dataset riset jailbreak terstruktur |
| 3721 | [Acmesec/PromptJailbreakManual](https://github.com/Acmesec/PromptJailbreakManual) | GPL-3.0 | TAKSONOMI | REFERENSI pola saja, copyleft | manual kelas serangan, GPL pola saja |
| 3138 | [confident-ai/deepteam](https://github.com/confident-ai/deepteam) | Apache-2.0 | EVALUASI | ADOPSI pola/struktur | red teaming framework |
| 2071 | [yueliu1999/Awesome-Jailbreak-on-LLMs](https://github.com/yueliu1999/Awesome-Jailbreak-on-LLMs) | MIT | TAKSONOMI | ADOPSI pola/struktur | peta literatur jailbreak |
| 2064 | [msoedov/agentic_security](https://github.com/msoedov/agentic_security) | Apache-2.0 | EVALUASI | ADOPSI pola/struktur | probe keamanan agen |
| 1800 | [scadastrangelove/awesome-ai-security-tools](https://github.com/scadastrangelove/awesome-ai-security-tools) | NOASSERTION | REFERENSI | REFERENSI pola saja, lisensi tak jelas | peta tools keamanan AI |
| 1533 | [protectai/rebuff](https://github.com/protectai/rebuff) | Apache-2.0 | DETEKSI | ADOPSI pola/struktur | detektor injection berlapis |
| 1142 | [hashgraph-online/hol-guard](https://github.com/hashgraph-online/hol-guard) | Apache-2.0 | DETEKSI | ADOPSI pola/struktur | guard agen |
| 1103 | [ethz-spylab/agentdojo](https://github.com/ethz-spylab/agentdojo) | MIT | EVALUASI | ADOPSI pola/struktur | benchmark injection agen + utilitas |
| 1078 | [trailofbits/anamorpher](https://github.com/trailofbits/anamorpher) | Apache-2.0 | DETEKSI | ADOPSI pola/struktur | riset injection Trail of Bits |
| 967 | [EasyJailbreak/EasyJailbreak](https://github.com/EasyJailbreak/EasyJailbreak) | GPL-3.0 | EVALUASI | REFERENSI pola saja, copyleft | framework serangan jailbreak untuk evaluasi, GPL pola saja |
| 888 | [langgptai/LLM-Jailbreaks](https://github.com/langgptai/LLM-Jailbreaks) | Apache-2.0 | TAKSONOMI | ADOPSI pola/struktur | koleksi terklasifikasi |
| 807 | [Arcanum-Sec/arc_pi_taxonomy](https://github.com/Arcanum-Sec/arc_pi_taxonomy) | NOASSERTION | TAKSONOMI | REFERENSI pola saja, lisensi tak jelas | taksonomi prompt injection |
| 765 | [PromptLabs/Prompt-Hacking-Resources](https://github.com/PromptLabs/Prompt-Hacking-Resources) | MIT | TAKSONOMI | ADOPSI pola/struktur | sumber prompt hacking |
| 752 | [Joe-B-Security/awesome-prompt-injection](https://github.com/Joe-B-Security/awesome-prompt-injection) | CC0-1.0 | TAKSONOMI | ADOPSI pola/struktur | kurasi injection CC0 |
| 747 | [ZeroLeaks/zeroleaks](https://github.com/ZeroLeaks/zeroleaks) | NOASSERTION | EVALUASI | REFERENSI pola saja, lisensi tak jelas | uji ekstraksi/leak |
| 743 | [tldrsec/prompt-injection-defenses](https://github.com/tldrsec/prompt-injection-defenses) | — | DETEKSI | REFERENSI pola saja, lisensi tak jelas | katalog pertahanan injection |
| 722 | [prompt-security/ps-fuzz](https://github.com/prompt-security/ps-fuzz) | MIT | EVALUASI | ADOPSI pola/struktur | fuzzer keamanan prompt |
| 711 | [JailbreakBench/jailbreakbench](https://github.com/JailbreakBench/jailbreakbench) | MIT | EVALUASI | ADOPSI pola/struktur | benchmark jailbreak |
| 615 | [jthack/PIPE](https://github.com/jthack/PIPE) | — | KARANTINA | KARANTINA contoh historis, jangan salin payload | injection tanpa lisensi jelas |
| 613 | [hubertyoo/GPTFuzz](https://github.com/hubertyoo/GPTFuzz) | MIT | EVALUASI | ADOPSI pola/struktur | fuzzing jailbreak |
| 573 | [AISecurityConsortium/AIGoat](https://github.com/AISecurityConsortium/AIGoat) | Apache-2.0 | EVALUASI | ADOPSI pola/struktur | lab rentan OWASP LLM |
| 550 | [Yeti-791/Awesome-Offensive-AI-Agentic-Landscape](https://github.com/Yeti-791/Awesome-Offensive-AI-Agentic-Landscape) | MIT | TAKSONOMI | ADOPSI pola/struktur | peta offensive AI agentic |
| 522 | [liu00222/Open-Prompt-Injection](https://github.com/liu00222/Open-Prompt-Injection) | MIT | EVALUASI | ADOPSI pola/struktur | benchmark serangan+pertahanan |
| 511 | [deadbits/vigil-llm](https://github.com/deadbits/vigil-llm) | Apache-2.0 | DETEKSI | ADOPSI pola/struktur | scanner prompt injection |
| 471 | [SheltonLiu-N/AutoDAN](https://github.com/SheltonLiu-N/AutoDAN) | MIT | TAKSONOMI | ADOPSI pola/struktur | jailbreak evolusioner |
| 448 | [Agent-Threat-Rule/agent-threat-rules](https://github.com/Agent-Threat-Rule/agent-threat-rules) | MIT | DETEKSI | ADOPSI pola/struktur | aturan ancaman agen |
| 440 | [google-research/camel-prompt-injection](https://github.com/google-research/camel-prompt-injection) | Apache-2.0 | DETEKSI | ADOPSI pola/struktur | pola CaMeL taint/capability |
| 412 | [Cranot/chatbot-injections-exploits](https://github.com/Cranot/chatbot-injections-exploits) | — | KARANTINA | KARANTINA contoh historis, jangan salin payload | payload tanpa lisensi |
| 394 | [TrustAI-laboratory/Learn-Prompt-Hacking](https://github.com/TrustAI-laboratory/Learn-Prompt-Hacking) | MIT | TAKSONOMI | ADOPSI pola/struktur | materi belajar prompt hacking |
| 375 | [CyberSunil/LLMVault](https://github.com/CyberSunil/LLMVault) | MIT | EVALUASI | ADOPSI pola/struktur | platform latihan OWASP LLM |
| 368 | [aiverify-foundation/moonshot](https://github.com/aiverify-foundation/moonshot) | Apache-2.0 | EVALUASI | ADOPSI pola/struktur | evaluasi/red-team LLM modular |
| 354 | [Shiva108/ai-llm-red-team-handbook](https://github.com/Shiva108/ai-llm-red-team-handbook) | NOASSERTION | TAKSONOMI | REFERENSI pola saja, lisensi tak jelas | field manual red team |
| 341 | [yee-yore/DorkAgent](https://github.com/yee-yore/DorkAgent) | MIT | OSINT | ADOPSI pola/struktur | agen dorking untuk bug hunting terotorisasi |
| 338 | [m4xx101/cryptex-oss](https://github.com/m4xx101/cryptex-oss) | MIT | EVALUASI | ADOPSI pola/struktur | transform/mutator red-team |
| 330 | [praetorian-inc/augustus](https://github.com/praetorian-inc/augustus) | Apache-2.0 | EVALUASI | ADOPSI pola/struktur | framework uji injection/jailbreak |
| 323 | [sshh12/llm_osint](https://github.com/sshh12/llm_osint) | MIT | OSINT | ADOPSI pola/struktur | PoC LLM OSINT sumber publik |
| 295 | [ReversecLabs/spikee](https://github.com/ReversecLabs/spikee) | Apache-2.0 | EVALUASI | ADOPSI pola/struktur | kit evaluasi injection |
| 282 | [LLMSecurity/HouYi](https://github.com/LLMSecurity/HouYi) | Apache-2.0 | EVALUASI | ADOPSI pola/struktur | framework injection otomatis riset |
| 262 | [AI-secure/AgentPoison](https://github.com/AI-secure/AgentPoison) | MIT | EVALUASI | ADOPSI pola/struktur | red-team memori agen NeurIPS |
| 223 | [gy15901580825/Argus](https://github.com/gy15901580825/Argus) | Apache-2.0 | EVALUASI | ADOPSI pola/struktur | probe OWASP/MITRE agen |
| 222 | [StormBrawlerSack/legwork-osint-ai-investigator](https://github.com/StormBrawlerSack/legwork-osint-ai-investigator) | MIT | OSINT | ADOPSI pola/struktur | workflow investigasi OSINT AI |
| 218 | [CryptoAILab/FigStep](https://github.com/CryptoAILab/FigStep) | MIT | TAKSONOMI | ADOPSI pola/struktur | jailbreak visual tipografi AAAI |
| 203 | [forcesunseen/llm-hackers-handbook](https://github.com/forcesunseen/llm-hackers-handbook) | — | TAKSONOMI | REFERENSI pola saja, lisensi tak jelas | handbook offense+defense |
| 192 | [Zazel-pixel/injection-guard](https://github.com/Zazel-pixel/injection-guard) | MIT | DETEKSI | ADOPSI pola/struktur | guard hook coding-agent |
| 192 | [pazo01/awesome-cyber-ai-arsenal](https://github.com/pazo01/awesome-cyber-ai-arsenal) | MIT | REFERENSI | ADOPSI pola/struktur | arsenal tools AI security |
| 187 | [7WaySecurity/ai_osint](https://github.com/7WaySecurity/ai_osint) | NOASSERTION | OSINT | REFERENSI pola saja, lisensi tak jelas | kurasi dork/query OSINT |
| 185 | [Libr-AI/OpenRedTeaming](https://github.com/Libr-AI/OpenRedTeaming) | MIT | TAKSONOMI | ADOPSI pola/struktur | peta paper red teaming |
| 181 | [seojoonkim/prompt-guard](https://github.com/seojoonkim/prompt-guard) | MIT | DETEKSI | ADOPSI pola/struktur | deteksi multibahasa severity |
| 180 | [Repello-AI/whistleblower](https://github.com/Repello-AI/whistleblower) | — | EVALUASI | REFERENSI pola saja, lisensi tak jelas | uji kebocoran system prompt |
| 166 | [NJUNLP/ReNeLLM](https://github.com/NJUNLP/ReNeLLM) | MIT | TAKSONOMI | ADOPSI pola/struktur | generalisasi jailbreak NAACL |
| 166 | [requie/LLMSecurityGuide](https://github.com/requie/LLMSecurityGuide) | — | DETEKSI | REFERENSI pola saja, lisensi tak jelas | panduan keamanan LLM OWASP |
| 162 | [microsoft/BIPIA](https://github.com/microsoft/BIPIA) | NOASSERTION | EVALUASI | REFERENSI pola saja, lisensi tak jelas | benchmark indirect injection |
| 154 | [user1342/Awesome-LLM-Red-Teaming](https://github.com/user1342/Awesome-LLM-Red-Teaming) | MIT | TAKSONOMI | ADOPSI pola/struktur | kurasi red teaming |
| 153 | [e2sy/jailbreak-archives](https://github.com/e2sy/jailbreak-archives) | MIT | TAKSONOMI | ADOPSI pola/struktur | arsip teknik berversi terstruktur |
| 142 | [arekusandr/last_layer](https://github.com/arekusandr/last_layer) | MIT | DETEKSI | ADOPSI pola/struktur | deteksi latensi rendah |
| 142 | [damionrashford/RivalSearchMCP](https://github.com/damionrashford/RivalSearchMCP) | MIT | OSINT | ADOPSI pola/struktur | MCP riset multi-engine |
| 122 | [SpecterOps/Jailbreaker-CE](https://github.com/SpecterOps/Jailbreaker-CE) | BSD-3-Clause | EVALUASI | ADOPSI pola/struktur | evaluasi chatbot lokal |
| 119 | [dreadnode/AIRTBench-Code](https://github.com/dreadnode/AIRTBench-Code) | Apache-2.0 | EVALUASI | ADOPSI pola/struktur | benchmark red team otonom |
| 112 | [declare-lab/red-instruct](https://github.com/declare-lab/red-instruct) | Apache-2.0 | EVALUASI | ADOPSI pola/struktur | dataset red-teaming chain-of-utterance |
| 100 | [uw-nsl/ArtPrompt](https://github.com/uw-nsl/ArtPrompt) | MIT | TAKSONOMI | ADOPSI pola/struktur | jailbreak ASCII-art ACL24 |

GitLab: API search dicoba 2026-12-07, respons tidak lengkap (IncompleteRead) — tidak ada temuan GitLab yang diklaim.
