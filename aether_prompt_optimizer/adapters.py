"""Registry dependensi opsional + kontrak adapter template prompting — TANPA dependensi dibundel.

Setiap adapter adalah antarmuka tipis: import malas (lazy) hanya saat
dipanggil, error jelas bila paket tidak terpasang, dan tidak ada kredensial
yang disimpan/dibaca modul ini. Keputusan adopsi studi 48: DSPy/GEPA/
TextGrad/PromptWizard diadopsi sebagai konsep (bukan implementasi
algoritma aslinya); paket aslinya
tetap tersedia lewat adapter ini bila pengguna memasangnya sendiri.
langfuse: hanya API inti MIT; direktori ee/ tidak disentuh.
"""
from __future__ import annotations
import importlib
from dataclasses import dataclass


class AdapterUnavailable(ImportError):
    """Paket adapter tidak terpasang; pesan memuat perintah instalasi."""


@dataclass(frozen=True)
class AdapterSpec:
    name: str
    module: str          # nama modul Python yang diimpor malas
    pip_package: str
    purpose: str
    license_note: str


ADAPTERS: dict[str, AdapterSpec] = {spec.name: spec for spec in [
    AdapterSpec("dspy", "dspy", "dspy", "program/signature optimizer (MIPRO, bootstrap few-shot)", "MIT"),
    AdapterSpec("gepa", "gepa", "gepa", "reflective Pareto optimizer", "MIT"),
    AdapterSpec("textgrad", "textgrad", "textgrad", "textual-gradient optimizer", "MIT"),
    AdapterSpec("promptwizard", "promptwizard", "promptwizard", "self-evolving critique-refine optimizer", "MIT"),
    AdapterSpec("promptfoo", "promptfoo", "promptfoo", "eval matrix + redteam (umumnya CLI Node; adapter memeriksa ketersediaan)", "MIT"),
    AdapterSpec("deepeval", "deepeval", "deepeval", "judge metrics (G-Eval dsb.)", "Apache-2.0"),
    AdapterSpec("garak", "garak", "garak", "vulnerability probes LLM", "Apache-2.0"),
    AdapterSpec("pyrit", "pyrit", "pyrit", "red-team orchestration (converter/scorer)", "MIT"),
    AdapterSpec("guardrails", "guardrails", "guardrails-ai", "output validators + reask/repair", "Apache-2.0"),
    AdapterSpec("langfuse", "langfuse", "langfuse", "prompt registry/versioning + tracing (inti MIT saja, ee/ tidak disentuh)", "MIT inti; ee/ terpisah"),
    AdapterSpec("guidance", "guidance", "guidance", "constrained generation grammar", "MIT"),
    AdapterSpec("outlines", "outlines", "outlines", "structured output (JSON Schema/regex/CFG)", "Apache-2.0"),
]}


def list_adapters() -> list[dict]:
    return [{"name": s.name, "module": s.module, "pip_package": s.pip_package,
             "purpose": s.purpose, "license": s.license_note,
             "available": is_available(s.name)}
            for s in ADAPTERS.values()]


def _spec(name: str) -> AdapterSpec:
    try:
        return ADAPTERS[name.lower()]
    except KeyError:
        raise ValueError(
            f"Adapter tak dikenal: {name}. Pilihan: {sorted(ADAPTERS)}") from None


def is_available(name: str) -> bool:
    spec = _spec(name)
    try:
        return importlib.util.find_spec(spec.module) is not None
    except (ImportError, ValueError):
        return False


def load_adapter(name: str):
    """Impor malas modul adapter; AdapterUnavailable bila belum terpasang."""
    spec = _spec(name)
    try:
        return importlib.import_module(spec.module)
    except ImportError as exc:
        raise AdapterUnavailable(
            f"Adapter '{spec.name}' butuh paket '{spec.pip_package}' yang belum "
            f"terpasang. Pasang sendiri: pip install {spec.pip_package} "
            f"(lisensi: {spec.license_note}). Toolkit inti tidak membundelnya."
        ) from exc


def adapter_status(name: str) -> dict:
    spec = _spec(name)
    return {"name": spec.name, "available": is_available(name),
            "pip_package": spec.pip_package, "purpose": spec.purpose,
            "license": spec.license_note}

class OptionalDependencyRegistry:
    """Nama jujur komponen ini: memeriksa ketersediaan paket opsional.
    Bukan adapter fungsional sampai kontrak di bawah diimplementasikan
    per ekosistem dan diuji."""

    @staticmethod
    def status():
        return list_adapters()

    @staticmethod
    def is_available(name):
        return is_available(name)


# Repo ADAPTER di matriks yang belum punya bridging runtime: REFERENSI
# sampai adapter template nyata ada (reconcile matrix vs runtime).
REFERENCE_ONLY = {
    "langchain": "template import/export belum diimplementasikan",
    "llama_index": "PromptTemplate adapter belum ada",
    "haystack": "PromptBuilder adapter belum ada",
    "adalflow": "workflow optimizer di luar scope prompting murni",
    "langfuse-registry": "integrasi registry belum ada; inti MIT saja",
}


class PromptTemplateAdapter:
    """Kontrak adapter template nyata: import/export/validate.
    Implementasi generik teks/JSON orisinal; adapter ekosistem mewarisi
    dan mengganti serialisasinya."""

    name = "generic-text"

    _SCORING_KEYS = ("expected", "answer", "label", "gold", "target")

    def import_template(self, source):
        # Scoring fields (expected/answer/label) TIDAK pernah masuk
        # canonical template: adapter tidak membawa jawaban ke model.
        if isinstance(source, dict):
            text = source.get("template") or source.get("prompt") or ""
        else:
            text = str(source)
        if not text.strip():
            raise ValueError("template kosong")
        return {"template": text, "variables": sorted(
            set(__import__("re").findall(r"\{\{\s*(\w+)\s*\}\}", text))),
            "provenance": "unknown", "trust": "untrusted"}

    def export_template(self, canonical):
        if isinstance(canonical, dict):
            leaked = [k for k in self._SCORING_KEYS if k in canonical]
            if leaked:
                raise ValueError(
                    f"export ditolak: scoring fields {leaked} tidak boleh "
                    "masuk template/model")
            return canonical["template"]
        return str(canonical)

    def validate_compatibility(self, template):
        try:
            canon = self.import_template(template)
        except (ValueError, TypeError) as exc:
            return {"compatible": False, "reason": str(exc)}
        return {"compatible": True, "variables": canon["variables"]}

