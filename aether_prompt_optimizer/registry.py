"""Release manager prompt: registry berversi semver, changelog, rollback, hash.

Model registry prompt berversi (pola langfuse inti MIT sebagai referensi;
fitur ee/ tidak disentuh) dibangun ulang orisinal sebagai berkas JSON lokal:
tanpa server, tanpa dependensi. Setiap rilis menyimpan hash SHA-256 isi,
sehingga rollback dan audit dapat diverifikasi mesin.
"""
from __future__ import annotations
import hashlib, json, re
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

_SEMVER = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")


def parse_semver(version: str) -> tuple[int, int, int]:
    m = _SEMVER.match(version or "")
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

    def __post_init__(self):
        parse_semver(self.version)
        if not self.created_at:
            self.created_at = datetime.now(timezone.utc).isoformat()
        expected = content_hash(self.prompt)
        if self.hash and self.hash != expected:
            raise ValueError(f"Hash tidak cocok untuk {self.name}@{self.version}")
        self.hash = expected

    def to_dict(self):
        return dict(self.__dict__)


class PromptRegistry:
    """Registry JSON: {prompts: {nama: {releases: [...], active: versi}}}."""

    def __init__(self, path: str | Path):
        self.path = Path(path)
        if self.path.exists():
            self.data = json.loads(self.path.read_text(encoding="utf-8"))
        else:
            self.data = {"prompts": {}}
        self.data.setdefault("prompts", {})

    def _save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(self.data, indent=2, ensure_ascii=False),
                             encoding="utf-8")

    def _entry(self, name: str) -> dict:
        return self.data["prompts"].setdefault(
            name, {"releases": [], "active": None})

    def publish(self, name: str, prompt: str, version: Optional[str] = None,
                bump: str = "patch", changelog: str = "",
                labels: Optional[list[str]] = None,
                activate: bool = True, invariants=None,
                config_vars=None) -> PromptRelease:
        from .security import release_gate
        gate = release_gate(prompt, invariants, config_vars)
        if not gate["releasable"]:
            raise ValueError(
                "Release gate fail-closed menolak prompt: "
                + "; ".join(v["id"] for v in gate["violations"]))
        entry = self._entry(name)
        existing = {r["version"] for r in entry["releases"]}
        if version is None:
            version = (bump_semver(max(existing, key=parse_semver), bump)
                       if existing else "1.0.0")
        parse_semver(version)
        if version in existing:
            raise ValueError(f"{name}@{version} sudah ada; rilis bersifat immutable")
        release = PromptRelease(name, version, prompt, changelog,
                                list(labels or []),
                                policy_version=gate["policy_version"],
                                policy_hash=gate["policy_hash"])
        entry["releases"].append(release.to_dict())
        entry["releases"].sort(key=lambda r: parse_semver(r["version"]))
        if activate:
            entry["active"] = version
        self._save()
        return release

    def get(self, name: str, version: Optional[str] = None) -> PromptRelease:
        entry = self.data["prompts"].get(name)
        if not entry or not entry["releases"]:
            raise KeyError(f"Prompt tidak ditemukan: {name}")
        wanted = version or entry["active"] or entry["releases"][-1]["version"]
        for rel in entry["releases"]:
            if rel["version"] == wanted:
                return PromptRelease(**rel)  # hash diverifikasi di konstruktor
        raise KeyError(f"Versi tidak ditemukan: {name}@{wanted}")

    def rollback(self, name: str, version: Optional[str] = None,
                 invariants=None, config_vars=None,
                 allow_policy_change: bool = False) -> PromptRelease:
        """Aktifkan kembali versi lama (default: versi sebelum aktif)."""
        entry = self.data["prompts"].get(name)
        if not entry or not entry["releases"]:
            raise KeyError(f"Prompt tidak ditemukan: {name}")
        versions = [r["version"] for r in entry["releases"]]
        if version is None:
            idx = versions.index(entry["active"]) if entry["active"] in versions \
                else len(versions) - 1
            if idx == 0:
                raise ValueError(f"{name}: tidak ada versi sebelum {versions[0]}")
            version = versions[idx - 1]
        release = self.get(name, version)
        # Rollback fail-closed: versi lama digerbang ulang dengan policy
        # kini; policy berbeda wajib diakui eksplisit pemanggil.
        from .security import release_gate, POLICY_HASH
        gate = release_gate(release.prompt, invariants, config_vars)
        if not gate["releasable"]:
            raise ValueError(
                "Rollback ditolak release gate kini: "
                + "; ".join(v["id"] for v in gate["violations"]))
        if (release.policy_hash and release.policy_hash != POLICY_HASH
                and not allow_policy_change):
            raise ValueError(
                "Rollback lintas versi policy keamanan "
                f"({release.policy_version} -> kini); "
                "akui eksplisit allow_policy_change=True")
        entry["active"] = version
        self._save()
        return release

    def list_prompts(self) -> list[dict]:
        out = []
        for name in sorted(self.data["prompts"]):
            entry = self.data["prompts"][name]
            out.append({"name": name, "active": entry["active"],
                        "versions": [r["version"] for r in entry["releases"]]})
        return out

    def changelog(self, name: str) -> list[dict]:
        entry = self.data["prompts"].get(name)
        if not entry:
            raise KeyError(f"Prompt tidak ditemukan: {name}")
        return [{"version": r["version"], "changelog": r["changelog"],
                 "hash": r["hash"][:12], "created_at": r["created_at"],
                 "active": r["version"] == entry["active"]}
                for r in entry["releases"]]

    def verify(self) -> list[str]:
        """Periksa semua hash; kembalikan daftar masalah (kosong = sehat)."""
        problems = []
        for name, entry in self.data["prompts"].items():
            for rel in entry["releases"]:
                if content_hash(rel["prompt"]) != rel["hash"]:
                    problems.append(f"{name}@{rel['version']}: hash tidak cocok")
                if not rel["prompt"].strip():
                    problems.append(f"{name}@{rel['version']}: prompt kosong")
        return problems
