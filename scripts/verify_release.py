#!/usr/bin/env python3
"""Manifest hash rilis + verifikasi read-only.

Generate: python3 scripts/verify_release.py
  Menulis docs/VERIFICATION-manifest.json. Berkas manifest ITU SENDIRI
  dikeluarkan dari daftar hash (self-hash mustahil konsisten).
Check:    python3 scripts/verify_release.py --check
  Membaca manifest, menghitung ulang hash tiap berkas, gagal (exit 1)
  bila ada yang beda/hilang/ekstra tak terdaftar. TIDAK menulis berkas
  apa pun — aman dijalankan pada checkout bersih.
"""
import hashlib, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
MANIFEST_REL = "docs/VERIFICATION-manifest.json"
# Hanya artefak build root + bytecode yang dikeluarkan; semua berkas
# lain (root, .github/, .gitignore, subdir build/ di docs/, .py di
# __pycache__/) masuk cakupan agar tamper/ekstra terdeteksi.
SKIP_ROOT = {"build", "aether_prompt_optimizer.egg-info", ".git"}

def collect() -> dict:
    files = {}
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or path.is_symlink() and not path.exists():
            continue
        rel_path = path.relative_to(ROOT)
        if rel_path.parts[0] in SKIP_ROOT:
            continue
        if "__pycache__" in rel_path.parts and path.suffix == ".pyc":
            continue
        rel = str(rel_path)
        if rel == MANIFEST_REL:
            continue  # self-hash dikeluarkan
        files[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
    return files

def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv not in ([], ["--check"]):
        print(f"argumen tak dikenal: {argv}; pakai tanpa argumen "
              f"(generate) atau --check (read-only)")
        return 2
    if "--check" in argv:
        manifest = json.loads((ROOT / MANIFEST_REL).read_text())
        listed = manifest["files_sha256"]
        assert MANIFEST_REL not in listed, "manifest tidak boleh self-hash"
        import aether_prompt_optimizer as pkg
        meta = []
        if manifest.get("version") != pkg.__version__:
            meta.append(f"METADATA version {manifest.get('version')} "
                        f"!= paket {pkg.__version__}")
        if manifest.get("file_count") != len(listed):
            meta.append("METADATA file_count tidak cocok")
        if "HOLD" not in str(manifest.get("claim_limit", "")):
            meta.append("METADATA claim_limit kehilangan batas HOLD")
        if meta:
            print("VERIFIKASI GAGAL:"); [print(" ", x) for x in meta]
            return 1
        actual = collect()
        problems = []
        for rel, digest in sorted(listed.items()):
            if rel not in actual:
                problems.append(f"HILANG {rel}")
            elif actual[rel] != digest:
                problems.append(f"BEDA {rel}")
        for rel in sorted(set(actual) - set(listed)):
            problems.append(f"EKSTRA tak terdaftar {rel}")
        if problems:
            print("VERIFIKASI GAGAL:"); [print(" ", x) for x in problems]
            return 1
        print(f"VERIFIKASI OK: {len(listed)} berkas cocok, "
              f"versi {manifest['version']}, manifest tidak self-hash")
        return 0
    import aether_prompt_optimizer as pkg
    files = collect()
    manifest = {
        "package": "aether-prompt-optimizer",
        "version": pkg.__version__,
        "policy_version": "aether-security-policy/" + pkg.__version__,
        "file_count": len(files),
        "manifest_excluded_from_hashes": MANIFEST_REL,
        "files_sha256": files,
        "test_command": "python3 -m unittest discover tests",
        "verify_command": "python3 scripts/verify_release.py --check",
        "claim_limit": "security-aware/constrained toolkit; security "
                       "assurance HOLD; Level 2 BLOCKED tanpa model nyata",
    }
    out = ROOT / MANIFEST_REL
    out.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    print(f"manifest: {len(files)} berkas (manifest sendiri dikeluarkan) -> {out}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
