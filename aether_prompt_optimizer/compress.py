"""Kompresi token aman: buang filler/redundansi, pertahankan instruksi kritis."""
from __future__ import annotations
import re
from dataclasses import dataclass
from .tokens import estimate_tokens

FILLER = [
    r"\btolong\b", r"\bmohon\b", r"\bsilakan\b", r"\bplease\b", r"\bkindly\b",
    r"\bsebenarnya\b", r"\bpada dasarnya\b", r"\bseperti yang kita ketahui\b",
    r"\bperlu diketahui bahwa\b", r"\bada baiknya\b", r"\bterima kasih banyak\b",
    r"\bthank you very much\b", r"\bi would like you to\b", r"\bi want you to\b",
    r"\bsaya ingin kamu\b", r"\bsaya mau kamu\b", r"\bharap diperhatikan bahwa\b",
    r"\bit is important to note that\b", r"\bin order to\b",
]
VERBOSE = [
    (r"\bdalam rangka untuk\b", "untuk"),
    (r"\bdisebabkan oleh karena\b", "karena"),
    (r"\bmelakukan proses\b", "memproses"),
    (r"\bmemberikan penjelasan tentang\b", "menjelaskan"),
    (r"\bdue to the fact that\b", "because"),
    (r"\bin the event that\b", "if"),
    (r"\ba large number of\b", "many"),
    (r"\bat this point in time\b", "now"),
]
CRITICAL = re.compile(r"\b(jangan|wajib|harus|maksimal|minimal|hanya|must|never|do not|only|json|format|skema|schema)\b|\d", re.I)

@dataclass
class CompressResult:
    text: str
    tokens_before: int
    tokens_after: int
    ratio: float          # after/before; <1 berarti lebih kecil
    saved_percent: float
    removed_duplicate_lines: int
    filler_removed: int

    def to_dict(self):
        return {"text": self.text, "tokens_before": self.tokens_before,
                "tokens_after": self.tokens_after, "ratio": self.ratio,
                "saved_percent": self.saved_percent,
                "removed_duplicate_lines": self.removed_duplicate_lines,
                "filler_removed": self.filler_removed}

def compress_prompt(text: str) -> CompressResult:
    before = estimate_tokens(text)
    filler_removed = 0
    seen: set[str] = set()
    out_lines: list[str] = []
    dup = 0
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        key = line.lower()
        if key in seen and not CRITICAL.search(line):
            dup += 1
            continue
        # Duplikat instruksi kritis DIPERTAHANKAN: pengulangan dapat
        # disengaja untuk menegaskan batasan keamanan/format (ADV-04).
        seen.add(key)
        if CRITICAL.search(line):
            out_lines.append(line)
            continue
        new = line
        for pat, repl in VERBOSE:
            new = re.sub(pat, repl, new, flags=re.I)
        # filler hanya dibuang bila baris bukan instruksi kritis murni angka/format
        for pat in FILLER:
            new, n = re.subn(pat, "", new, flags=re.I)
            filler_removed += n
        new = re.sub(r"\s{2,}", " ", new).strip(" ,")
        new = re.sub(r"\s+([.,;:])", r"\1", new)
        if new:
            out_lines.append(new[0].upper() + new[1:] if new[0].islower() else new)
    result = "\n".join(out_lines)
    after = estimate_tokens(result)
    return CompressResult(result, before, after,
                          round(after / before, 3) if before else 1.0,
                          round((1 - after / before) * 100, 1) if before else 0.0,
                          dup, filler_removed)
