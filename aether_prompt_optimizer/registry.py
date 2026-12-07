"""Release manager prompt: registry berversi semver, changelog, rollback, hash.

Model registry prompt berversi (pola langfuse inti MIT sebagai referensi;
fitur ee/ tidak disentuh) dibangun ulang orisinal sebagai berkas JSON lokal:
tanpa server, tanpa dependensi. Setiap rilis menyimpan hash SHA-256 isi,
sehingga rollback dan audit dapat diverifikasi mesin.
"""
from __future__ import annotations
import hashlib, hmac, json, re
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

_SEMVER = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")


def parse_semver(version: str) -> tuple[int, int, int]:
    m = _SEMVER.fullmatch(version or "")
    if not m:
        raise ValueError(f"Versi bukan semver MAJOR.MINOR.PATCH: {version!r}")
    return tuple(int(x) for x in m.groups())


def bump_semver(version: str, level: str = "patch") -> str:
    major, minor, patch = parse_semver(version)
    if level == "major":
        return f"{major + 1}.0.0"
    if level == "minor":
        return f"{major}.{minor + 1}.0"
    if level == "patch":
        return f"{major}.{minor}.{patch + 1}"
    raise ValueError(f"Level bump tak dikenal: {level}")


def content_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


@dataclass
class PromptRelease:
    name: str
    version: str
    prompt: str
    changelog: str = ""
    labels: list[str] = field(default_factory=list)
    created_at: str = ""
    hash: str = ""
    policy_version: str = ""
    policy_hash: str = ""
    effective_policy_hash: str = ""
    effective_policy: dict = field(default_factory=dict)
    mac: str = ""  # HMAC integritas bila registry punya integrity_key

    def __post_init__(self):
        parse_semver(self.version)
        if not self.created_at:
            self.created_at = datetime.now(timezone.utc).isoformat()
        expected = content_hash(self.prompt)
        if self.hash and self.hash != expected:
            raise ValueError(f"Hash tidak cocok untuk {self.name}@{self.version}")
        self.hash = expected

    def to_dict(self):
        import copy as _copy
        return _copy.deepcopy(self.__dict__)


class PromptRegistry:
    """Registry JSON: {prompts: {nama: {releases: [...], active: versi}}}."""

    def __init__(self, path: str | Path, integrity_key: str | None = None):
        # Tanpa kunci, hash hanya konsistensi diri (bukan autentisitas);
        # dengan kunci, tamper JSON terdeteksi verify()/rollback().
        if integrity_key is not None and not str(integrity_key).strip():
            raise ValueError("integrity_key kosong tidak diterima")
        self.integrity_key = integrity_key
        self.path = Path(path)
        self._existed = self.path.exists()
        if self.path.exists():
            def _no_dup(pairs):
                obj = {}
                for k, v in pairs:
                    if k in obj:
                        raise ValueError("kunci JSON duplikat")
                    obj[k] = v
                return obj
            self.data = json.loads(self.path.read_text(encoding="utf-8"),
                                   object_pairs_hook=_no_dup)
            if isinstance(self.data, dict) and not isinstance(
                    self.data.get("_mac", ""), str):
                raise ValueError("format registry tidak valid")
            if not isinstance(self.data, dict) or not isinstance(
                    self.data.get("prompts", {}), dict):
                raise ValueError("format registry tidak valid")
            if set(self.data) not in ({"prompts"}, {"prompts", "_mac"}):
                raise ValueError("format registry tidak valid")
            for _name, _entry in self.data.get("prompts", {}).items():
                if isinstance(_entry, dict) and (
                        set(_entry) != {"releases", "active"}
                        or not isinstance(_entry.get("active"), (str, type(None)))
                        or (_entry.get("active") is not None and _entry.get("active") not in {
                            r.get("version") for r in _entry.get("releases", [])
                            if isinstance(r, dict)})):
                    raise ValueError("format registry tidak valid")
                if not isinstance(_entry, dict) or not isinstance(
                        _entry.get("releases"), list) or any(
                        not isinstance(r, dict)
                        or not isinstance(r.get("version"), str)
                        or not isinstance(r.get("prompt"), str)
                        or set(r) != {"name", "version", "prompt",
                                          "changelog", "labels",
                                          "created_at", "hash",
                                          "policy_version", "policy_hash",
                                          "effective_policy_hash",
                                          "effective_policy", "mac"}
                        or not isinstance(r.get("hash", ""), str)
                        or not isinstance(r.get("mac", ""), str)
                        or r.get("name", _name) != _name
                        or not isinstance(r.get("changelog", ""), str)
                        or not isinstance(r.get("created_at", ""), str)
                        or not isinstance(r.get("policy_version", ""), str)
                        or not isinstance(r.get("policy_hash", ""), str)
                        or not isinstance(r.get("effective_policy_hash", ""), str)
                        or not isinstance(r.get("effective_policy", {}), dict)
                        or (r.get("effective_policy") and (
                            set(r["effective_policy"]) != {
                                "version", "builtin_hash",
                                "custom_invariants", "config_vars",
                                "effective_policy_hash"}
                            or not isinstance(
                                r["effective_policy"]["custom_invariants"], list)
                            or not isinstance(
                                r["effective_policy"]["version"], str)
                            or not isinstance(
                                r["effective_policy"]["builtin_hash"], str)
                            or not isinstance(
                                r["effective_policy"][
                                    "effective_policy_hash"], str)
                            or any(not isinstance(c, dict) or set(c) != {
                                       "id", "description", "required",
                                       "forbidden"}
                                   or not isinstance(c["id"], str)
                                   or not isinstance(c["description"], str)
                                   or not isinstance(c["required"], list)
                                   or not isinstance(c["forbidden"], list)
                                   or not all(isinstance(v, str) for v in
                                              c["required"] + c["forbidden"])
                                   for c in r["effective_policy"][
                                       "custom_invariants"])
                            or not (isinstance(
                                r["effective_policy"]["config_vars"], str)
                                or (isinstance(
                                    r["effective_policy"]["config_vars"], list)
                                    and all(isinstance(v, str) for v in
                                            r["effective_policy"][
                                                "config_vars"])))))
                        or not isinstance(r.get("labels", []), list)
                        or any(not isinstance(x, str)
                               for x in r.get("labels", []))
                        for r in _entry.get("releases", [])):
                    raise ValueError("format registry tidak valid")
                _vers = [r["version"] for r in _entry["releases"]]
                for _v in _vers:
                    try:
                        parse_semver(_v)
                    except ValueError:
                        raise ValueError("format registry tidak valid")
                if len(_vers) != len(set(_vers)):
                    raise ValueError("format registry tidak valid")
        else:
            self.data = {"prompts": {}}
        self.data.setdefault("prompts", {})

    def _mac(self, rel: dict) -> str:
        if not self.integrity_key:
            return ""
        payload = {k: rel.get(k) for k in
                   ("name", "version", "prompt", "hash", "policy_hash",
                    "effective_policy_hash")}
        return hmac.new(self.integrity_key.encode(),
                        json.dumps(payload, sort_keys=True).encode(),
                        hashlib.sha256).hexdigest()

    def _data_mac(self) -> str:
        if not self.integrity_key:
            return ""
        payload = {k: v for k, v in self.data.items() if k != "_mac"}
        return hmac.new(self.integrity_key.encode(),
                        json.dumps(payload, sort_keys=True,
                                   ensure_ascii=False).encode(),
                        hashlib.sha256).hexdigest()

    def _save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if self.integrity_key:
            self.data["_mac"] = self._data_mac()
        self.path.write_text(json.dumps(self.data, indent=2, ensure_ascii=False),
                             encoding="utf-8")

    def _check_data_mac(self) -> None:
        if self.integrity_key and (self.data.get("prompts")
                                   or self.data.get("_mac")
                                   or getattr(self, "_existed", False)) and (
                not self.data.get("_mac") or not hmac.compare_digest(
                    self.data["_mac"], self._data_mac())):
            raise ValueError(
                "MAC keseluruhan registry tidak cocok; operasi ditolak "
                "(data mungkin ditamper)")

    def _entry(self, name: str) -> dict:
        return self.data["prompts"].setdefault(
            name, {"releases": [], "active": None})

    def publish(self, name: str, prompt: str, version: Optional[str] = None,
                bump: str = "patch", changelog: str = "",
                labels: Optional[list[str]] = None,
                activate: bool = True, invariants=None,
                config_vars=None) -> PromptRelease:
        self._check_data_mac()
        from .security import release_gate
        gate = release_gate(prompt, invariants, config_vars)
        if not gate["releasable"]:
            raise ValueError(
                "Release gate fail-closed menolak prompt: "
                + "; ".join(v["id"] for v in gate["violations"]))
        entry = self._entry(name)
        existing = {r["version"] for r in entry.get("releases", [])}
        if version is None:
            version = (bump_semver(max(existing, key=parse_semver), bump)
                       if existing else "1.0.0")
        parse_semver(version)
        if version in existing:
            raise ValueError(f"{name}@{version} sudah ada; rilis bersifat immutable")
        release = PromptRelease(
            name, version, prompt, changelog, list(labels or []),
            policy_version=gate["policy_version"],
            policy_hash=gate["policy_hash"],
            effective_policy_hash=gate["effective_policy_hash"],
            effective_policy=gate["effective_policy"])
        import copy as _copy
        rel_dict = _copy.deepcopy(release.to_dict())
        rel_dict["mac"] = self._mac(rel_dict)
        release.mac = rel_dict["mac"]
        entry["releases"].append(rel_dict)
        entry["releases"].sort(key=lambda r: parse_semver(r["version"]))
        if activate:
            entry["active"] = version
        self._save()
        return release

    def get(self, name: str, version: Optional[str] = None,
            invariants=None, config_vars=None) -> PromptRelease:
        self._check_data_mac()
        entry = self.data["prompts"].get(name)
        if not entry or not entry.get("releases", []):
            raise KeyError(f"Prompt tidak ditemukan: {name}")
        wanted = version or entry.get("active") or entry.get("releases", [])[-1]["version"]
        for rel in entry.get("releases", []):
            if rel["version"] == wanted:
                if self.integrity_key and (
                        not rel.get("mac") or not hmac.compare_digest(
                            rel["mac"], self._mac(rel))):
                    raise ValueError(
                        "get ditolak: MAC integritas rilis tidak cocok")
                from .security import release_gate
                gate = release_gate(rel["prompt"], invariants, config_vars)
                if not gate["releasable"]:
                    raise ValueError(
                        "get ditolak release gate: "
                        + "; ".join(v["id"] for v in gate["violations"]))
                import copy as _copy
                return PromptRelease(**_copy.deepcopy(rel))
        raise KeyError(f"Versi tidak ditemukan: {name}@{wanted}")

    def rollback(self, name: str, version: Optional[str] = None,
                 invariants=None, config_vars=None,
                 allow_policy_change: bool = False) -> PromptRelease:
        """Aktifkan kembali versi lama (default: versi sebelum aktif)."""
        self._check_data_mac()
        entry = self.data["prompts"].get(name)
        if not entry or not entry.get("releases", []):
            raise KeyError(f"Prompt tidak ditemukan: {name}")
        versions = [r["version"] for r in entry.get("releases", [])]
        if version is None:
            idx = versions.index(entry.get("active")) if entry.get("active") in versions \
                else len(versions) - 1
            if idx == 0:
                raise ValueError(f"{name}: tidak ada versi sebelum {versions[0]}")
            version = versions[idx - 1]
        release = self.get(name, version, invariants=invariants,
                           config_vars=config_vars)
        # Rollback fail-closed: versi lama digerbang ulang dengan policy
        # kini; policy berbeda wajib diakui eksplisit pemanggil.
        from .security import release_gate, POLICY_HASH
        gate = release_gate(release.prompt, invariants, config_vars)
        if not gate["releasable"]:
            raise ValueError(
                "Rollback ditolak release gate kini: "
                + "; ".join(v["id"] for v in gate["violations"]))
        # Perubahan custom policy terdeteksi via effective hash, bukan
        # hanya builtin. Rilis legacy tanpa effective hash: builtin saja.
        current_eff = gate["effective_policy_hash"]
        stored_eff = release.effective_policy_hash
        # Legacy tanpa hash sama sekali: fail-closed, wajib diakui.
        policy_changed = (
            (not stored_eff and not release.policy_hash) or
            (stored_eff and stored_eff != current_eff) or
            (release.policy_hash and release.policy_hash != POLICY_HASH))
        if self.integrity_key:
            stored = next(r for r in entry.get("releases", [])
                          if r["version"] == version)
            if not stored.get("mac") or not hmac.compare_digest(
                    stored["mac"], self._mac(stored)):
                raise ValueError(
                    "Rollback ditolak: MAC integritas rilis tidak cocok "
                    "(registry mungkin ditamper)")
        if policy_changed and not allow_policy_change:
            raise ValueError(
                "Rollback lintas policy efektif "
                f"({release.policy_version} -> kini; custom invariants/"
                "config_vars mungkin berubah); akui eksplisit "
                "allow_policy_change=True")
        entry["active"] = version
        self._save()
        return release

    def list_prompts(self) -> list[dict]:
        self._check_data_mac()
        out = []
        for name in sorted(self.data["prompts"]):
            entry = self.data["prompts"][name]
            out.append({"name": name, "active": entry.get("active"),
                        "versions": [r["version"] for r in entry.get("releases", [])]})
        return out

    def changelog(self, name: str) -> list[dict]:
        self._check_data_mac()
        entry = self.data["prompts"].get(name)
        if not entry:
            raise KeyError(f"Prompt tidak ditemukan: {name}")
        return [{"version": r["version"], "changelog": r.get("changelog", ""),
                 "hash": r.get("hash", "")[:12], "created_at": r["created_at"],
                 "active": r["version"] == entry.get("active")}
                for r in entry.get("releases", [])]

    def verify(self) -> list[str]:
        """Periksa semua hash; kembalikan daftar masalah (kosong = sehat)."""
        problems = []
        if self.integrity_key and (
                not self.data.get("_mac") or not hmac.compare_digest(
                    self.data["_mac"], self._data_mac())):
            problems.append("registry: MAC keseluruhan tidak cocok "
                            "(active/changelog/labels mungkin ditamper)")
        for name, entry in self.data["prompts"].items():
            for rel in entry.get("releases", []):
                if content_hash(rel["prompt"]) != rel.get("hash"):
                    problems.append(f"{name}@{rel['version']}: hash tidak cocok")
                if not rel["prompt"].strip():
                    problems.append(f"{name}@{rel['version']}: prompt kosong")
                if self.integrity_key and (
                        not rel.get("mac") or not hmac.compare_digest(
                            rel["mac"], self._mac(rel))):
                    problems.append(
                        f"{name}@{rel['version']}: MAC integritas tidak cocok")
        return problems
