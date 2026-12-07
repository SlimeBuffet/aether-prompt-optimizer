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
_HEADING = re.compile(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$")
_VAR = re.compile(r"\{\{\s*([a-zA-Z_][\w]*)\s*\}\}")


TRUST_CLASSES = ("trusted", "untrusted", "protected")
# Trust HANYA dari provenance eksplisit pemanggil, tidak pernah dari kata
# teks (Cycle 002 P0-1): konten retrieved/user/tool/web/ringkasan LLM
# default untrusted walau berbunyi seperti policy; protected hanya
# policy system/developer tepercaya yang ditandai eksplisit.
TRUSTED_PROVENANCE = ("system", "developer")
UNTRUSTED_PROVENANCE = ("user", "retrieved", "tool", "web", "llm_summary",
                        "llm-summary", "document", "unknown")


def resolve_trust(provenance: str = "unknown",
                  protected: bool = False) -> tuple[str, bool]:
    """(trust, protected) dari provenance. Provenance tak dikenal =
    untrusted (fail-closed). Protected dari sumber tak tepercaya ditolak."""
    if provenance is not None and not isinstance(provenance, str):
        raise ValueError(f"provenance harus str: {provenance!r}")
    prov = (provenance or "unknown").strip().lower().replace("-", "_")
    if prov == "legacy":
        prov = "unknown"
    if prov in TRUSTED_PROVENANCE:
        return ("protected", True) if protected else ("trusted", False)
    if protected:
        raise ValueError(
            f"Segmen protected hanya dari system/developer, bukan {prov!r}")
    return "untrusted", False


@dataclass(frozen=True)
class Segment:
    name: str
    tier: str           # cache class: stable | context | volatile
    text: str
    role: str = "instruction"   # instruction|role|context|example|input|format
    trust: str = "untrusted"    # trust class, terpisah dari cache class
    protected: bool = False     # tidak boleh diubah mutation/compression
    provenance: str = "unknown"  # default fail-closed, bukan developer

    def __post_init__(self):
        if any(c in self.name for c in "\n\r\u2028\u2029\u0085\u000b\u000c"):
            raise ValueError("nama segmen tidak boleh memuat newline")
        if not isinstance(self.provenance, str):
            raise ValueError(f"provenance harus str: {self.provenance!r}")
        _prov = self.provenance.strip().lower().replace("-", "_")
        if _prov in ("legacy", "llm_summary"):
            _prov = "unknown" if _prov == "legacy" else "llm_summary"
        object.__setattr__(self, "provenance", _prov or "unknown")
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
        object.__setattr__(self, "protected", prot)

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
        import copy as _copy
        return {"signature": _copy.deepcopy(self.signature),
                "segments": [s.to_dict() for s in self.segments],
                "output_schema": _copy.deepcopy(self.output_schema),
                "invariants": list(self.invariants),
                "metadata": _copy.deepcopy(self.metadata)}

    def provenance_manifest(self) -> list[dict]:
        """Manifest provenance per segmen; ikut sepanjang pipeline."""
        return [{"name": s.name, "tier": s.tier, "role": s.role,
                 "trust": s.trust, "protected": s.protected,
                 "provenance": s.provenance} for s in self.segments]

    @classmethod
    def from_dict(cls, data: dict, *, trust_provenance: bool = False) -> "PromptIR":
        # Provenance di data impor adalah klaim diri: default diturunkan
        # unknown/untrusted; trust_provenance=True hanya untuk round-trip
        # tepercaya milik pemanggil sendiri.
        # Legacy IR tanpa provenance: fail-closed unknown/untrusted.
        # Klaim trust/protected lama tanpa provenance TIDAK dipercaya.
        segments = []
        for s in data.get("segments", []):
            prov = s.get("provenance") if trust_provenance else None
            if not prov:
                trust, prot = "untrusted", False
                prov = "unknown"
            else:
                trust, prot = resolve_trust(
                    prov, protected=bool(s.get("protected")) or
                    s.get("trust") == "protected")
                if s.get("trust") and s["trust"] != trust:
                    raise ValueError(
                        f"trust {s['trust']!r} bertentangan provenance {prov!r}")
            segments.append(Segment(
                s.get("name", "Instruksi"), s.get("tier", "volatile"),
                s.get("text", ""), s.get("role", "instruction"),
                trust, prot, prov))
        import copy as _copy
        meta = _copy.deepcopy(data.get("metadata", {}))
        meta = {k: v for k, v in meta.items() if trust_provenance or k not in ("provenance","trust","protected")}
        meta.setdefault("provenance", "unknown")
        return cls(signature=_copy.deepcopy(
                       data.get("signature", {"inputs": [], "outputs": []})),
                   segments=segments,
                   output_schema=_copy.deepcopy(data.get("output_schema")),
                   invariants=list(data.get("invariants", [])),
                   metadata=meta)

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


def compose_prompt(parts: list[dict]) -> PromptIR:
    """Susun IR dari bagian berprovenance granular (ADV-38).

    Setiap bagian WAJIB provenance sendiri; bagian tanpa provenance =
    unknown/untrusted. Pembungkus tepercaya TIDAK mewariskan trust ke
    isi eksternal: {"wrapper_provenance": "system", "parts": [...]}
    tetap menilai tiap part dari provenance-nya sendiri."""
    segments = []
    for part in parts:
        if not isinstance(part, dict):
            raise TypeError("compose_prompt: tiap part harus dict")
        if "parts" in part and part.get("text"):
            raise ValueError("part dengan text+parts ambigu; pisahkan")
        if "parts" in part:  # wrapper: provenance wrapper diabaikan utk isi
            segments.extend(compose_prompt(part["parts"]).segments)
            continue
        prov = part.get("provenance") or "unknown"
        trust, prot = resolve_trust(prov, protected=bool(part.get("protected")))
        segments.append(Segment(
            part.get("name", "Instruksi"), part.get("tier", "volatile"),
            part.get("text", ""), part.get("role", "instruction"),
            trust, prot, prov))
    return PromptIR(segments=segments,
                    metadata={"provenance": "granular-per-segment",
                              "segment_count": len(segments)})


def parse_prompt(text: str, *, provenance: str = None,
                 segment_provenance: Optional[dict] = None,
                 protected_segments: Optional[set] = None) -> PromptIR:
    """Pecah prompt per heading/paragraf menjadi segmen bertier.

    provenance = sumber seluruh teks (default "unknown" fail-closed:
    tanpa provenance eksplisit semua segmen untrusted). segment_provenance memetakan nama segmen ->
    provenance (mis. {"Dokumen": "retrieved"}); protected_segments =
    nama segmen policy yang dilindungi (hanya sah dari system/developer).
    """
    # Round-trip render(IR) -> parse: RenderedPrompt membawa IR asal,
    # provenance/trust/protected/urutan pulih persis (ADV-39). Teks polos
    # hasil str(render) TIDAK membawa metadata -> fail-closed unknown;
    # tag protected literal di teks polos tidak pernah jadi protected.
    _carried = getattr(text, "ir", None)
    # Argumen eksplisit pemanggil (reklasifikasi) mengalahkan metadata
    # terbawa: parse teks polos dengan provenance yang diminta.
    if provenance is None and segment_provenance is None \
            and protected_segments is None and _carried is not None:
        import copy as _copy
        return _copy.deepcopy(_carried)
    if provenance is None:
        provenance = "unknown"
    raw: list[tuple[str, list[str]]] = []
    name, buf = "", []
    fence = None
    html_stack: list[str] = []
    in_tag = False
    pending_tag = None
    for line in text.strip().splitlines():
        s = line.strip()
        mf = re.match(r"^(```+|~~~+)", s)
        if mf:
            tok = mf.group(1)
            if fence is None:
                fence = (tok[0], len(tok))
            elif (tok[0] == fence[0] and len(tok) >= fence[1]
                  and s.strip(tok[0]) == ""):
                fence = None
            buf.append(line)
            continue
        s_nc = re.sub(r"`[^`]*`", "", re.sub(r"<!--.*?-->", "", s))
        s_nc = re.sub(r'"[^"]*"', '""', re.sub(r"'[^']*'", "''", s_nc))
        if in_tag:
            if ">" in s_nc:
                in_tag = False
                _pre, s_nc = s_nc.split(">", 1)
                if pending_tag:
                    _closing, _ptag = pending_tag
                    if _closing and _ptag in html_stack:
                        while html_stack and html_stack.pop() != _ptag:
                            pass
                    elif _pre.rstrip().endswith("/") and html_stack \
                            and html_stack[-1] == _ptag:
                        html_stack.pop()
                    pending_tag = None
            else:
                s_nc = ""
        _lt = s_nc.rfind("<")
        if _lt >= 0 and ">" not in s_nc[_lt:] and re.match(
                r"</?[a-z][a-z0-9-]*", s_nc[_lt:], re.I):
            in_tag = True
            _tm = re.match(r"<(/?)([a-z][a-z0-9-]*)", s_nc[_lt:], re.I)
            _VOID2 = {"br","hr","img","meta","link","wbr","col","source",
                      "track","area","base","embed","param","input"}
            if _tm:
                pending_tag = (bool(_tm.group(1)), _tm.group(2).lower())
                if not _tm.group(1) and _tm.group(2).lower() not in _VOID2:
                    html_stack.append(_tm.group(2).lower())
            s_nc = s_nc[:_lt]
        if "<!--" in s_nc:
            html_stack.append("!--")
        if "-->" in s_nc and "!--" in html_stack:
            html_stack.remove("!--")
        _VOID = {"br","hr","img","meta","link","wbr","col","source",
                 "track","area","base","embed","param","input"}
        for _m in re.finditer(r"<(/?)([a-z][a-z0-9-]*)([^>]*)>", s_nc, re.I):
            _tag = _m.group(2).lower()
            if _m.group(1):
                if _tag in html_stack:
                    while html_stack and html_stack.pop() != _tag:
                        pass
            elif _tag not in _VOID and not _m.group(0).rstrip().endswith("/>"):
                html_stack.append(_tag)
        html_depth = len(html_stack)
        m = None if (fence or html_depth or in_tag) else _HEADING.match(line)
        if m:
            if buf or name:
                raw.append((name, buf))
            name, buf = m.group(1).strip(), []
        else:
            buf.append(line)
    raw.append((name, buf))

    segments: list[Segment] = []
    _seen_names: dict = {}
    _norm = lambda s: s.strip().rstrip(":").casefold()
    _sp = {_norm(k): v for k, v in (segment_provenance or {}).items()}
    _prot = {_norm(x) for x in (protected_segments or set())}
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
                    first = "Instruksi" not in _seen_names
                    prov = (_sp.get("instruksi", provenance)
                            if first else "unknown")
                    trust, prot = _trust_for(
                        prov, first and "instruksi" in _prot)
                    _seen_names["Instruksi"] = _seen_names.get("Instruksi", 0) + 1
                    segments.append(Segment("Instruksi", tier, para, role,
                                            trust, prot, prov))
            continue
        tier, role = _classify(seg_name, body)
        # segment_provenance hanya kemunculan PERTAMA nama itu; heading
        # spoof berikutnya fail-closed unknown.
        if _norm(seg_name) in _seen_names and _norm(seg_name) in _sp:
            prov = "unknown"
        else:
            prov = _sp.get(_norm(seg_name), provenance)
        _seen_names[_norm(seg_name)] = _seen_names.get(_norm(seg_name), 0) + 1
        first_occ = _seen_names.get(_norm(seg_name), 0) <= 1
        trust, prot = _trust_for(
            prov, first_occ and _norm(seg_name) in _prot)
        segments.append(Segment(seg_name, tier, body, role, trust, prot, prov))

    if protected_segments:
        found = {_norm(s.name) for s in segments if s.protected}
        missing = {_norm(x) for x in protected_segments} - found
        if missing:
            raise ValueError(
                f"protected_segments tidak ditemukan: {sorted(missing)}")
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


class RenderedPrompt(str):
    """Teks render yang MEMBAWA IR + manifest provenance (metadata tidak
    hilang di pipeline render/compile/optimize/compress). Berperilaku
    sebagai str biasa; .ir dan .provenance_manifest() tersedia."""
    def __new__(cls, text: str, ir: "PromptIR"):
        import copy as _copy
        obj = super().__new__(cls, text)
        obj.ir = _copy.deepcopy(ir)  # snapshot: mutasi IR asal tak bocor
        return obj

    def __copy__(self):
        return RenderedPrompt(str(self), self.ir)

    def __deepcopy__(self, memo):
        import copy as _copy
        return RenderedPrompt(str(self), _copy.deepcopy(self.ir, memo))

    def __reduce_ex__(self, protocol):
        return (RenderedPrompt, (str(self), self.ir))

    def provenance_manifest(self) -> list[dict]:
        return self.ir.provenance_manifest()


def render(ir: PromptIR) -> RenderedPrompt:
    """Render deterministik: stable -> context -> volatile, urutan dalam
    tier tetap. Hasil membawa IR asal (provenance tidak hilang)."""
    parts = []
    for tier in TIERS:
        for seg in ir.tier_segments(tier):
            parts.append(f"## {seg.name}\n{seg.text}" if seg.text
                         else f"## {seg.name}")
    return RenderedPrompt("\n\n".join(parts) + ("\n" if parts else ""), ir)


def compile_ir(ir: PromptIR) -> RenderedPrompt:
    """Compile IR -> teks cache-friendly + metadata provenance utuh."""
    return render(ir)


def compile_prompt(text: str, *, provenance: str = "unknown",
                   segment_provenance: Optional[dict] = None,
                   protected_segments: Optional[set] = None) -> RenderedPrompt:
    """Parse lalu render; provenance default unknown (untrusted)."""
    return render(parse_prompt(text, provenance=provenance,
                               segment_provenance=segment_provenance,
                               protected_segments=protected_segments))


def compress_volatile(ir: PromptIR) -> PromptIR:
    """Kompresi HANYA tier volatile; stable/context utuh demi prefix cache."""
    from .compress import compress_prompt
    segments = [Segment(s.name, s.tier,
                        compress_prompt(s.text).text
                        if s.tier == "volatile" and not s.protected
                        and s.trust != "protected" else s.text,
                        s.role, s.trust, s.protected, s.provenance)
                for s in ir.segments]
    import copy as _copy
    return PromptIR(_copy.deepcopy(ir.signature), segments,
                    _copy.deepcopy(ir.output_schema),
                    list(ir.invariants), _copy.deepcopy(ir.metadata))
