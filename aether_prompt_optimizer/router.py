"""Intake/task-profiler + technique router + deteksi konflik antar-teknik.

Taksonomi teknik disintesis orisinal dari studi 48 repo inti dan registry
502 repo (dair-ai, promptslab, dsb. sebagai atribusi ide). Router memilih
teknik berdasarkan profil tugas, bukan menumpuk semua teknik sekaligus.
"""
from __future__ import annotations
import re
from dataclasses import dataclass, field

# name -> (keluarga, biaya relatif 1-5, konflik, kapan dipakai)
TECHNIQUES: dict[str, dict] = {
    "structured_prompt": {"family": "struktur", "cost": 1, "conflicts": [],
        "when": "hampir semua tugas: seksi peran/tugas/batasan/format terpisah"},
    "role_prompting": {"family": "struktur", "cost": 1, "conflicts": ["security_hardening"],
        "when": "keahlian domain spesifik; role terstruktur, bukan persona kosong"},
    "few_shot": {"family": "contoh", "cost": 2, "conflicts": ["prompt_compression"],
        "when": "format/label sulit dijelaskan; 2-8 contoh representatif"},
    "zero_shot_schema": {"family": "output", "cost": 1, "conflicts": ["few_shot"],
        "when": "output terstruktur tanpa contoh; skema JSON mengunci format"},
    "chain_of_thought": {"family": "reasoning", "cost": 3,
        "conflicts": ["direct_answer", "json_only_output", "latency_budget"],
        "when": "reasoning multi-langkah; pisahkan penalaran dari jawaban akhir"},
    "self_consistency": {"family": "reasoning", "cost": 5,
        "conflicts": ["latency_budget", "cost_budget"],
        "when": "jawaban tunggal berisiko; sampling majemuk + voting mayoritas"},
    "tree_of_thoughts": {"family": "reasoning", "cost": 5,
        "conflicts": ["latency_budget", "cost_budget", "direct_answer"],
        "when": "pencarian solusi bercabang dengan evaluator; mahal"},
    "decomposition": {"family": "reasoning", "cost": 2, "conflicts": [],
        "when": "tugas besar dipecah sub-tugas terverifikasi satu per satu"},
    "react_agent": {"family": "agent", "cost": 4, "conflicts": ["direct_answer"],
        "when": "perlu tool/observasi; loop pikir-aksi-observasi terbatas"},
    "rag_grounding": {"family": "grounding", "cost": 3, "conflicts": [],
        "when": "jawaban dari dokumen; sitasi + abstain bila tak ada bukti"},
    "self_verification": {"family": "kualitas", "cost": 2, "conflicts": ["latency_budget"],
        "when": "periksa kriteria sebelum menjawab; tangkap klaim tanpa dasar"},
    "delimiter_defense": {"family": "keamanan", "cost": 1, "conflicts": [],
        "when": "input/dokumen tak tepercaya; delimiter + pernyataan data"},
    "security_hardening": {"family": "keamanan", "cost": 1, "conflicts": ["role_prompting"],
        "when": "hierarki instruksi + invarian keras; persona tak boleh melonggarkan"},
    "cache_friendly_tiering": {"family": "efisiensi", "cost": 1,
        "conflicts": ["prompt_compression"],
        "when": "prompt berulang; tier stable di depan, volatile di belakang"},
    "prompt_compression": {"family": "efisiensi", "cost": 2,
        "conflicts": ["cache_friendly_tiering", "few_shot"],
        "when": "konteks volatile panjang; hanya tier volatile, ukur kualitas"},
    "direct_answer": {"family": "output", "cost": 1,
        "conflicts": ["chain_of_thought", "tree_of_thoughts", "react_agent"],
        "when": "klasifikasi/ekstraksi sederhana; jawaban langsung tanpa penalaran tampak"},
    "json_only_output": {"family": "output", "cost": 1, "conflicts": ["chain_of_thought"],
        "when": "konsumen mesin; hanya JSON valid, penalaran internal saja"},
    "latency_budget": {"family": "batasan", "cost": 1,
        "conflicts": ["self_consistency", "tree_of_thoughts", "chain_of_thought"],
        "when": "batasan latensi/biaya ketat dinyatakan eksplisit"},
    "cost_budget": {"family": "batasan", "cost": 1,
        "conflicts": ["self_consistency", "tree_of_thoughts"],
        "when": "anggaran token/panggilan terbatas"},
    "media_prompt_spec": {"family": "media", "cost": 1, "conflicts": [],
        "when": "image/video: subjek, gaya, cahaya, kamera, negative prompt"},
}

_TASK_PATTERNS = [
    ("klasifikasi", r"klasifikasi|classify|sentimen|labeli|kategorikan"),
    ("ekstraksi", r"ekstrak|extract|ambil (field|data)|parse"),
    ("ringkasan", r"ringkas|summar|intisari"),
    ("reasoning", r"hitung|matematika|logika|buktikan|reasoning|soal cerita|optimasi kombinatorial"),
    ("coding", r"kode|code|program|fungsi|bug|refactor|python|javascript"),
    ("rag", r"dokumen|sumber|sitasi|citation|berdasarkan (teks|artikel)|rag\b"),
    ("agent", r"tool|agen|agent|browse|cari di web|api\b|eksekusi"),
    ("media", r"gambar|image|video|foto|ilustrasi|midjourney|stable diffusion"),
    ("kreatif", r"cerita|puisi|naskah|copywriting|slogan|kreatif"),
]


@dataclass
class TaskProfile:
    task_type: str = "umum"
    complexity: int = 1            # 1-5
    untrusted_input: bool = False
    needs_tools: bool = False
    needs_schema: bool = False
    needs_grounding: bool = False
    latency_sensitive: bool = False
    cost_sensitive: bool = False
    repeated_calls: bool = False
    signals: list[str] = field(default_factory=list)

    def to_dict(self):
        return dict(self.__dict__)


def profile_task(text: str, hints: dict | None = None) -> TaskProfile:
    low = text.lower()
    profile = TaskProfile()
    for name, pattern in _TASK_PATTERNS:
        if re.search(pattern, low):
            profile.task_type = name
            profile.signals.append(f"task_type={name}")
            break
    profile.untrusted_input = bool(re.search(
        r"input pengguna|user input|dokumen|teks berikut|ulasan|komentar|email masuk", low))
    profile.needs_tools = profile.task_type == "agent"
    profile.needs_schema = bool(re.search(r"json|skema|schema|terstruktur|field", low)) \
        or profile.task_type in ("klasifikasi", "ekstraksi")
    profile.needs_grounding = profile.task_type == "rag" or "sitasi" in low
    profile.latency_sensitive = bool(re.search(r"cepat|real-?time|latensi|segera", low))
    profile.cost_sensitive = bool(re.search(r"hemat|murah|anggaran|budget|token", low))
    profile.repeated_calls = bool(re.search(r"berulang|batch|setiap (request|permintaan)|ribuan", low))
    steps = len(re.findall(r"langkah|step|kemudian|lalu|setelah itu", low))
    profile.complexity = min(5, 1 + (len(text) > 400) + (steps >= 2)
                             + (profile.task_type in ("reasoning", "agent", "coding"))
                             + (profile.needs_grounding and profile.needs_tools))
    for key, value in (hints or {}).items():
        if hasattr(profile, key):
            setattr(profile, key, value)
            profile.signals.append(f"hint {key}={value}")
    return profile


def detect_conflicts(names: list[str]) -> list[dict]:
    conflicts, seen = [], set()
    chosen = set(names)
    for name in names:
        for other in TECHNIQUES.get(name, {}).get("conflicts", []):
            if other in chosen and (other, name) not in seen:
                seen.add((name, other))
                conflicts.append({"pair": [name, other],
                                  "resolution": _resolution(name, other)})
    return conflicts


def _resolution(a: str, b: str) -> str:
    pair = {a, b}
    if "json_only_output" in pair:
        return "Penalaran internal saja; output akhir JSON murni (pisahkan kanal)."
    if "latency_budget" in pair or "cost_budget" in pair:
        return "Turunkan teknik mahal (sampling/search) atau longgarkan anggaran eksplisit."
    if pair == {"cache_friendly_tiering", "prompt_compression"}:
        return "Kompresi hanya tier volatile/context; tier stable dibekukan demi cache."
    if pair == {"few_shot", "prompt_compression"}:
        return "Pilih contoh lebih sedikit tapi representatif; jangan kompres contoh."
    if pair == {"role_prompting", "security_hardening"}:
        return "Role boleh, tetapi invarian keamanan tetap di atas persona."
    if "direct_answer" in pair:
        return "Tugas sederhana: jawaban langsung; reasoning hanya bila kompleksitas naik."
    return "Pilih satu berdasarkan profil tugas; jangan tumpuk keduanya."


def recommend(text: str, hints: dict | None = None, max_n: int = 8) -> dict:
    profile = profile_task(text, hints)
    scored: list[tuple[int, str, str]] = []

    def add(score, name, why):
        scored.append((score, name, why))

    add(90, "structured_prompt", "fondasi semua prompt produksi")
    if profile.untrusted_input or profile.needs_grounding:
        add(95, "delimiter_defense", "input/dokumen tak tepercaya terdeteksi")
        add(85, "security_hardening", "hierarki instruksi + invarian keras")
    if profile.needs_grounding:
        add(92, "rag_grounding", "jawaban wajib ter-grounding + sitasi/abstain")
    if profile.needs_tools:
        add(90, "react_agent", "tugas membutuhkan tool/observasi")
    if profile.needs_schema:
        add(88, "zero_shot_schema", "output terstruktur untuk konsumen mesin")
        add(80, "json_only_output", "kunci format akhir")
    if profile.task_type in ("klasifikasi", "ekstraksi") and profile.complexity <= 2:
        add(86, "direct_answer", "tugas sederhana, penalaran tampak tak perlu")
        add(70, "few_shot", "contoh label memperjelas batas kelas")
    if profile.task_type == "reasoning" or profile.complexity >= 4:
        add(88, "chain_of_thought", "reasoning multi-langkah")
        add(82, "decomposition", "pecah sub-masalah terverifikasi")
        add(78, "self_verification", "verifikasi hasil akhir")
        if not profile.latency_sensitive and not profile.cost_sensitive:
            add(60, "self_consistency", "sampling majemuk bila anggaran memungkinkan")
    if profile.task_type == "media":
        add(90, "media_prompt_spec", "spesifikasi subjek/gaya/kamera/negative")
    if profile.task_type == "coding":
        add(84, "decomposition", "rencana -> implementasi -> tes")
        add(80, "self_verification", "periksa edge case sebelum menjawab")
    if profile.repeated_calls:
        add(87, "cache_friendly_tiering", "panggilan berulang: prefix stabil")
    if profile.cost_sensitive:
        add(75, "prompt_compression", "hemat token pada tier volatile")
        add(72, "cost_budget", "nyatakan anggaran eksplisit")
    if profile.latency_sensitive:
        add(74, "latency_budget", "nyatakan batas latensi eksplisit")

    best: dict[str, tuple[int, str]] = {}
    for score, name, why in scored:
        if name not in best or score > best[name][0]:
            best[name] = (score, why)
    ranked = sorted(best.items(), key=lambda kv: (-kv[1][0], kv[0]))[:max_n]
    names = [name for name, _ in ranked]
    return {"profile": profile.to_dict(),
            "recommendations": [
                {"technique": name, "score": score, "why": why,
                 "family": TECHNIQUES[name]["family"],
                 "cost": TECHNIQUES[name]["cost"],
                 "when": TECHNIQUES[name]["when"]}
                for name, (score, why) in ranked],
            "conflicts": detect_conflicts(names)}
