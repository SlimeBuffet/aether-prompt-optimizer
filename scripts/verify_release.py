#!/usr/bin/env python3
"""Manifest hash rilis + verifikasi read-only.

Generate: python3 scripts/verify_release.py
  Menulis docs/VERIFICATION-manifest.json. Berkas manifest ITU SENDIRI
  dikeluarkan dari daftar hash (self-hash mustahil konsisten).
Check:    python3 scripts/verify_release.py --check
  Membaca manifest, menghitung ulang hash tiap berkas, gagal (exit 1)
  bila ada yang beda/hilang/ekstra tak terdaftar. TIDAK menulis berkas
  apa pun — aman dijalankan pada checkout bersih.

Cakupan (Cycle 006): semua berkas reguler di bawah root repo, termasuk
root, .github/, .gitignore, docs/, skills/, tests/, benchmarks/.
Pengecualian persis: direktori root build/, aether_prompt_optimizer.egg-info/,
.git/; bytecode __pycache__/*.pyc; dan manifest itu sendiri (self-hash).
Symlink TIDAK PERNAH diterima di cakupan (satu-satunya pengecualian:
isi .git/) — valid, rusak (broken), maupun menunjuk keluar root,
termasuk symlink .pyc di __pycache__ dan symlink bernama build/
egg-info, semuanya dilaporkan `SYMLINK <rel> -> <target>` dan gagal
exit 1, deterministik terurut; generate menolak menulis manifest bila
ada symlink. Direktori kosong tidak dihash (bukan berkas).
"""
import hashlib, json, pathlib, sys
sys.dont_write_bytecode = True  # --check benar-benar read-only
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
MANIFEST_REL = "docs/VERIFICATION-manifest.json"
# Hanya artefak build root + bytecode yang dikeluarkan; semua berkas
# lain (root, .github/, .gitignore, subdir build/ di docs/, .py di
# __pycache__/) masuk cakupan agar tamper/ekstra terdeteksi.
SKIP_ROOT = {"build", "aether_prompt_optimizer.egg-info", ".git"}

def collect() -> tuple:
    """(files, symlinks): hash berkas reguler + daftar symlink terlarang.

    Symlink diperiksa SEBELUM is_file agar broken symlink tidak lolos
    diam-diam dan symlink keluar-root tidak dihash dari targetnya.
    """
    files, symlinks = {}, []
    for path in sorted(ROOT.rglob("*")):
        rel_path = path.relative_to(ROOT)
        if rel_path.parts[0] == ".git":
            continue  # metadata git di luar cakupan, termasuk symlink-nya
        rel = str(rel_path)
        # Symlink dicek SEBELUM pengecualian build/egg-info/.pyc agar
        # symlink bytecode/root-terlarang tidak lolos diam-diam.
        if path.is_symlink():
            symlinks.append(f"SYMLINK {rel} -> {path.readlink()}")
            continue
        # Nonreguler juga dicek sebelum pengecualian: FIFO/socket
        # bernama build/egg-info atau __pycache__/*.pyc tidak lolos.
        if not path.is_dir() and not path.is_file():
            symlinks.append(f"NONREGULER {rel}")
            continue
        if rel_path.parts[0] in SKIP_ROOT:
            continue
        if "__pycache__" in rel_path.parts and path.suffix == ".pyc":
            continue
        if path.is_dir():
            continue
        if rel == MANIFEST_REL:
            continue  # self-hash dikeluarkan
        files[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
    return files, symlinks

def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv not in ([], ["--check"]):
        print(f"argumen tak dikenal: {argv}; pakai tanpa argumen "
              f"(generate) atau --check (read-only)")
        return 2
    if "--check" in argv:
        manifest_path = ROOT / MANIFEST_REL
        if manifest_path.is_symlink() or not manifest_path.is_file():
            print("VERIFIKASI GAGAL:")
            print(f"  SYMLINK/HILANG {MANIFEST_REL}")
            return 1
        manifest = json.loads(manifest_path.read_text())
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
        actual, symlinks = collect()
        problems = list(symlinks)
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
    files, symlinks = collect()
    if symlinks:
        print("GENERATE DITOLAK, symlink terlarang:")
        [print(" ", x) for x in symlinks]
        return 1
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
