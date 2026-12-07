"""Restrukturisasi cache-friendly.

Prinsip (vLLM Automatic Prefix Caching, SGLang RadixAttention,
GPTCache): prefix yang identik antar-request dapat dipakai ulang.
Maka segmen STABIL (peran, instruksi, contoh, skema) di depan,
segmen DINAMIS (timestamp, ID, input pengguna) di belakang.
"""
from __future__ import annotations
import re
from dataclasses import dataclass
from .tokens import estimate_tokens, tokenize_words

_DYNAMIC = [
    r"\b\d{4}-\d{2}-\d{2}([T ]\d{2}:\d{2}(:\d{2})?)?\b",
    r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b",
    r"\b(session|request|user|trace)[ _-]?id\s*[:=]",
    r"\{\{?\s*[a-z_]+\s*\}?\}",
    r"\b(waktu saat ini|current time|hari ini|today is|sekarang pukul)\b",
    r"^\s*(input|pertanyaan|query|dokumen|document)\s*[:>]",
]
_STABLE_HINTS = ["kamu adalah", "you are", "instruksi", "aturan", "format",
                 "contoh", "example", "batasan", "jangan", "wajib", "skema", "schema"]

def classify_segment(seg: str) -> str:
    low = seg.lower()
    if any(re.search(p, seg, re.I) for p in _DYNAMIC):
        # placeholder di dalam instruksi stabil tetap dinamis: ia berubah per request
        return "dynamic"
    return "stable"

def split_segments(text: str) -> list[str]:
    parts = re.split(r"\n\s*\n", text.strip())
    if len(parts) == 1:
        parts = [l for l in text.strip().splitlines() if l.strip()]
    return [p.strip() for p in parts if p.strip()]

@dataclass
class CacheOrderResult:
    reordered: str
    stable: list[str]
    dynamic: list[str]
    stable_tokens: int
    dynamic_tokens: int
    stable_ratio: float
    moved: int

    def to_dict(self):
        return {"reordered": self.reordered, "stable_segments": len(self.stable),
                "dynamic_segments": len(self.dynamic),
                "stable_tokens": self.stable_tokens, "dynamic_tokens": self.dynamic_tokens,
                "stable_ratio": self.stable_ratio, "moved_segments": self.moved}

def cache_order(text: str, dynamic_header: str = "## Konteks Dinamis (per-request)") -> CacheOrderResult:
    segs = split_segments(text)
    stable = [s for s in segs if classify_segment(s) == "stable"]
    dynamic = [s for s in segs if classify_segment(s) == "dynamic"]
    moved = sum(1 for i, s in enumerate(segs)
                if classify_segment(s) == "dynamic" and i < len(stable))
    body = "\n\n".join(stable)
    if dynamic:
        body += ("\n\n" if body else "") + dynamic_header + "\n" + "\n\n".join(dynamic)
    st, dt = estimate_tokens("\n\n".join(stable)), estimate_tokens("\n\n".join(dynamic))
    total = st + dt
    return CacheOrderResult(body, stable, dynamic, st, dt,
                            round(st / total, 3) if total else 1.0, moved)

def common_prefix(a: str, b: str) -> str:
    n = min(len(a), len(b)); i = 0
    while i < n and a[i] == b[i]:
        i += 1
    return a[:i]

def batch_cache_estimate(prompts: list[str], block_tokens: int = 16) -> dict:
    """Estimasi potensi cache hit batch.

    - common_prefix: prefix karakter bersama semua prompt.
    - radix sharing: proporsi kata yang berada di jalur trie bersama
      (simulasi RadixAttention: cabang bersama dipakai ulang).
    - block reuse: token prefix bersama dibulatkan ke blok
      (vLLM APC memakai hash per blok; sisa blok tak terpakai).
    """
    if not prompts:
        return {"prompts": 0, "common_prefix_chars": 0, "common_prefix_tokens": 0,
                "avg_tokens": 0, "estimated_hit_ratio": 0.0, "radix_shared_ratio": 0.0,
                "block_tokens": block_tokens, "reusable_blocks": 0}
    prefix = prompts[0]
    for p in prompts[1:]:
        prefix = common_prefix(prefix, p)
    avg_tokens = sum(estimate_tokens(p) for p in prompts) / len(prompts)
    prefix_tokens = estimate_tokens(prefix)
    reusable_blocks = prefix_tokens // block_tokens
    reusable_tokens = reusable_blocks * block_tokens
    # radix trie atas kata
    root: dict = {}
    total_words = 0
    for p in prompts:
        node = root
        for w in tokenize_words(p):
            total_words += 1
            node = node.setdefault(w, {"_count": 0})
            node["_count"] += 1
    shared = 0
    def walk(node):
        nonlocal shared
        for k, v in node.items():
            if k == "_count":
                continue
            if v.get("_count", 0) > 1:
                shared += v["_count"] - 1  # kemunculan ulang = hit
            walk(v)
    walk(root)
    return {
        "prompts": len(prompts),
        "common_prefix_chars": len(prefix),
        "common_prefix_tokens": prefix_tokens,
        "avg_tokens": round(avg_tokens, 1),
        "reusable_blocks": reusable_blocks,
        "block_tokens": block_tokens,
        "estimated_hit_ratio": round(min(1.0, reusable_tokens / avg_tokens), 3) if avg_tokens else 0.0,
        "radix_shared_ratio": round(shared / total_words, 3) if total_words else 0.0,
    }



def prefix_stability(prompts: list[str]) -> dict:
    """Stabilitas prefix yang terukur lokal. Ini BUKAN cache hit aktual:
    hit provider hanya terbukti dari telemetry provider (cached tokens)."""
    est = batch_cache_estimate(prompts)
    return {"prefix_stability_ratio": est["estimated_hit_ratio"],
            "common_prefix_tokens": est["common_prefix_tokens"],
            "radix_shared_ratio": est["radix_shared_ratio"],
            "provider_cache_hit": None,
            "note": "provider_cache_hit butuh telemetry provider; "
                    "estimasi lokal bukan bukti hit"}
