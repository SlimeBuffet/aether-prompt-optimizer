"""Adapter opsional ke ekosistem prompting — TANPA dependensi dibundel.

Setiap adapter adalah antarmuka tipis: import malas (lazy) hanya saat
dipanggil, error jelas bila paket tidak terpasang, dan tidak ada kredensial
yang disimpan/dibaca modul ini. Keputusan adopsi studi 48: DSPy/GEPA/
TextGrad/PromptWizard dibangun ulang sebagai modul inti; paket aslinya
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
