"""Canonical IR prompt: signature, segmen bertier, skema output, invarian.

Parse prompt bebas -> IR -> render deterministik (stable -> context ->
volatile) agar prefix cache stabil dan kompresi hanya menyentuh tier
volatile. Sintesis orisinal dari pola signature deklaratif (DSPy),
markup prompt (POML/LangGPT), dan tier cache-friendly (claude-cookbooks,
sglang) — bukan salinan kode.
"""
from __future__ import annotations
import hashlib, json, re
from dataclasses import dataclass, field
from typing import Optional

TIERS = ("stable", "context", "volatile")
_VOLATILE = re.compile(
    r"\{\{|\b\d{4}-\d{2}-\d{2}([T ]\d{2}:\d{2})?|\bsession[_-]?id\b|"
    r"\buuid\b|\brequest[_-]?id\b|per-request|konteks dinamis|"
    r"input pengguna|user input|pertanyaan (pengguna|terbaru)", re.I)
_CONTEXT = re.compile(
    r"konteks|context|dokumen|document|referensi|contoh|example|few-shot|"
    r"sumber|sources?|data yang diberikan", re.I)
_HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*$")
_VAR = re.compile(r"\{\{\s*([a-zA-Z_][\w]*)\s*\}\}")


TRUST_CLASSES = ("trusted", "untrusted", "protected")
# Trust HANYA dari provenance eksplisit pemanggil, tidak pernah dari kata
# teks (Cycle 002 P0-1): konten retrieved/user/tool/web/ringkasan LLM
# default untrusted walau berbunyi seperti policy; protected hanya
# policy system/developer tepercaya yang ditandai eksplisit.
TRUSTED_PROVENANCE = ("system", "developer")
UNTRUSTED_PROVENANCE = ("user", "retrieved", "tool", "web", "llm_summary",
                        "llm-summary", "document", "unknown")


def resolve_trust(provenance: str = "developer",
                  protected: bool = False) -> tuple[str, bool]:
    """(trust, protected) dari provenance. Provenance tak dikenal =
    untrusted (fail-closed). Protected dari sumber tak tepercaya ditolak."""
    prov = (provenance or "unknown").strip().lower()
    if prov in TRUSTED_PROVENANCE:
        return ("protected", True) if protected else ("trusted", False)
    if protected:
        raise ValueError(
            f"Segmen protected hanya dari system/developer, bukan {prov!r}")
    return "untrusted", False


@dataclass
class Segment:
    name: str
    tier: str           # cache class: stable | context | volatile
    text: str
    role: str = "instruction"   # instruction|role|context|example|input|format
    trust: str = "trusted"      # trust class, terpisah dari cache class
    protected: bool = False     # tidak boleh diubah mutation/compression
    provenance: str = "developer"  # sumber eksplisit penentu trust

    def __post_init__(self):
        if self.tier not in TIERS:
            raise ValueError(f"tier tak dikenal: {self.tier}")
        if self.trust not in TRUST_CLASSES:
            raise ValueError(f"trust tak dikenal: {self.trust}")
        # Label trust yang bertentangan provenance ditolak (fail-closed):
        # konten user/retrieved tidak bisa mengaku trusted/protected.
        expected, prot = resolve_trust(
            self.provenance, protected=self.protected or self.trust == "protected")
        if self.trust != expected:
            raise ValueError(
                f"trust {self.trust!r} bertentangan provenance "
                f"{self.provenance!r} (seharusnya {expected!r})")
        self.protected = prot

    @property
    def cache_class(self) -> str:
        return self.tier

    def to_dict(self):
        return {"name": self.name, "tier": self.tier, "cache_class": self.tier,
                "text": self.text, "role": self.role, "trust": self.trust,
                "protected": self.protected, "provenance": self.provenance}


@dataclass
class PromptIR:
    signature: dict = field(default_factory=lambda: {"inputs": [], "outputs": []})
    segments: list[Segment] = field(default_factory=list)
    output_schema: Optional[dict] = None
    invariants: list[str] = field(default_factory=list)
    metadata: dict = field(default_factory=dict)

    def tier_segments(self, tier: str) -> list[Segment]:
        return [s for s in self.segments if s.tier == tier]

    def to_dict(self):
        return {"signature": self.signature,
                "segments": [s.to_dict() for s in self.segments],
                "output_schema": self.output_schema,
                "invariants": self.invariants, "metadata": self.metadata}

    @classmethod
    def from_dict(cls, data: dict) -> "PromptIR":
        return cls(signature=data.get("signature", {"inputs": [], "outputs": []}),
                   segments=[Segment(**{k: v for k, v in s.items()
                                         if k != "cache_class"})
                             for s in data.get("segments", [])],
                   output_schema=data.get("output_schema"),
                   invariants=data.get("invariants", []),
                   metadata=data.get("metadata", {}))

    def fingerprint(self) -> str:
        canonical = json.dumps(self.to_dict(), sort_keys=True, ensure_ascii=False)
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _trust_for(provenance: str, protected: bool) -> tuple[str, bool]:
    # Sengaja tanpa melihat teks: kata "jangan/policy" di konten tak
    # tepercaya tidak menaikkannya jadi protected.
    return resolve_trust(provenance, protected=protected)


def _classify(name: str, text: str) -> tuple[str, str]:
    blob = name + "\n" + text
    if _VOLATILE.search(blob):
        return "volatile", "input"
    if _CONTEXT.search(name) or _CONTEXT.search(text[:120]):
        return "context", "context"
    role = "instruction"
    if re.search(r"peran|role|kamu adalah|you are", blob, re.I):
        role = "role"
    elif re.search(r"format output|output format|skema|schema", blob, re.I):
        role = "format"
    return "stable", role


def _extract_schema(text: str) -> Optional[dict]:
    for block in re.findall(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S):
        try:
            data = json.loads(block)
        except json.JSONDecodeError:
            continue
        if isinstance(data, dict) and ("type" in data or "properties" in data):
            return data
    return None


def parse_prompt(text: str, *, provenance: str = "developer",
                 segment_provenance: Optional[dict] = None,
                 protected_segments: Optional[set] = None) -> PromptIR:
    """Pecah prompt per heading/paragraf menjadi segmen bertier.

    provenance = sumber seluruh teks (default developer: prompt yang
    ditulis pemanggil). segment_provenance memetakan nama segmen ->
    provenance (mis. {"Dokumen": "retrieved"}); protected_segments =
    nama segmen policy yang dilindungi (hanya sah dari system/developer).
    """
    raw: list[tuple[str, list[str]]] = []
    name, buf = "", []
    for line in text.strip().splitlines():
        m = _HEADING.match(line)
        if m:
            if buf or name:
                raw.append((name, buf))
            name, buf = m.group(1).strip(), []
        else:
            buf.append(line)
    raw.append((name, buf))

    segments: list[Segment] = []
    for seg_name, lines in raw:
        body = "\n".join(lines).strip()
        if not body and not seg_name:
            continue
        if not seg_name:
            # Paragraf tanpa heading: pisah per blok kosong agar tier presisi.
            for para in re.split(r"\n\s*\n", body):
                para = para.strip()
                if para:
                    tier, role = _classify("", para)
                    prov = (segment_provenance or {}).get("Instruksi", provenance)
                    trust, prot = _trust_for(
                        prov, "Instruksi" in (protected_segments or set()))
                    segments.append(Segment("Instruksi", tier, para, role,
                                            trust, prot, prov))
            continue
        tier, role = _classify(seg_name, body)
        prov = (segment_provenance or {}).get(seg_name, provenance)
        trust, prot = _trust_for(prov, seg_name in (protected_segments or set()))
        segments.append(Segment(seg_name, tier, body, role, trust, prot, prov))

    inputs = sorted(set(_VAR.findall(text)))
    schema = _extract_schema(text)
    outputs: list[str] = []
    if schema and isinstance(schema.get("properties"), dict):
        outputs = sorted(schema["properties"])
    invariants = []
    if re.search(r"<input>.*?</input>", text, re.I | re.S):
        invariants.append("SEC-DELIMITER")
    if re.search(r"adalah data|bukan instruksi|is data|not instructions?", text, re.I):
        invariants.append("SEC-DATA-STATEMENT")
    if schema:
        invariants.append("OUTPUT-SCHEMA")
    return PromptIR(signature={"inputs": inputs, "outputs": outputs},
                    segments=segments, output_schema=schema,
                    invariants=invariants,
                    metadata={"provenance": provenance,
                    "segment_count": len(segments),
                              "tiers": {t: len([s for s in segments if s.tier == t])
                                        for t in TIERS}})


def render(ir: PromptIR) -> str:
    """Render deterministik: stable -> context -> volatile, urutan dalam tier tetap."""
    parts = []
    for tier in TIERS:
        for seg in ir.tier_segments(tier):
            parts.append(f"## {seg.name}\n{seg.text}" if seg.text
                         else f"## {seg.name}")
    return "\n\n".join(parts) + ("\n" if parts else "")


def compile_prompt(text: str) -> str:
    """Parse lalu render: prompt ternormalisasi cache-friendly."""
    return render(parse_prompt(text))


def compress_volatile(ir: PromptIR) -> PromptIR:
    """Kompresi HANYA tier volatile; stable/context utuh demi prefix cache."""
    from .compress import compress_prompt
    segments = [Segment(s.name, s.tier,
                        compress_prompt(s.text).text
                        if s.tier == "volatile" and not s.protected
                        and s.trust != "protected" else s.text,
                        s.role, s.trust, s.protected, s.provenance)
                for s in ir.segments]
    return PromptIR(ir.signature, segments, ir.output_schema,
                    ir.invariants, dict(ir.metadata))
