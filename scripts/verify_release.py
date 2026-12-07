#!/usr/bin/env python3
"""Generate docs/VERIFICATION-manifest.json: hash tiap berkas rilis +
ringkasan tes, agar evaluator eksternal memverifikasi tanpa halaman
commit. Jalankan dari root repo: python3 scripts/verify_release.py
"""
import hashlib
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
INCLUDE = ("aether_prompt_optimizer", "tests", "skills", "docs",
           "benchmarks", "examples", "scripts")
SKIP = {"__pycache__", "build", "aether_prompt_optimizer.egg-info"}


def main() -> int:
    files = {}
    for top in INCLUDE:
        for path in sorted((ROOT / top).rglob("*")):
            if path.is_file() and not (set(path.parts) & SKIP):
                rel = str(path.relative_to(ROOT))
                files[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
    for name in ("README.md", "pyproject.toml", "LICENSE", "NOTICE",
                 "QUARANTINE.md", "THIRD_PARTY_LEDGER.csv"):
        path = ROOT / name
        if path.exists():
            files[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    import aether_prompt_optimizer as pkg
    manifest = {
        "package": "aether-prompt-optimizer",
        "version": pkg.__version__,
        "policy_version": "aether-security-policy/1.4.0",
        "file_count": len(files),
        "files_sha256": files,
        "test_command": "python3 -m unittest discover tests",
        "claim_limit": "security-aware/constrained toolkit; security "
                       "assurance HOLD; Level 2 BLOCKED tanpa model nyata",
    }
    out = ROOT / "docs" / "VERIFICATION-manifest.json"
    out.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    print(f"manifest: {len(files)} berkas -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
