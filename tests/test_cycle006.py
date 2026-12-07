"""Cycle 006: clean-install log aktual v1.5.1 + verifier symlink.

Security assurance HOLD, Level 2 BLOCKED — tidak berubah.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import aether_prompt_optimizer as pkg

ROOT = Path(__file__).resolve().parent.parent


def copy_repo(td):
    dst = Path(td) / "repo"
    shutil.copytree(ROOT, dst, symlinks=True,
                    ignore=shutil.ignore_patterns(
                        "build", "*.egg-info", "__pycache__"))
    return dst


def check(dst):
    return subprocess.run(
        [sys.executable, "scripts/verify_release.py", "--check"],
        cwd=dst, capture_output=True, text=True)


class SymlinkDeterministic(unittest.TestCase):
    def test_valid_symlink_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            dst = copy_repo(td)
            os.symlink("README.md", dst / "link-valid.md")
            r = check(dst)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("SYMLINK link-valid.md -> README.md", r.stdout)

    def test_broken_symlink_rejected_not_skipped(self):
        with tempfile.TemporaryDirectory() as td:
            dst = copy_repo(td)
            os.symlink("tidak-ada.md", dst / "link-rusak.md")
            r = check(dst)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("SYMLINK link-rusak.md -> tidak-ada.md", r.stdout)

    def test_out_of_root_symlink_rejected_not_hashed(self):
        with tempfile.TemporaryDirectory() as td:
            dst = copy_repo(td)
            outside = Path(td) / "outside.txt"
            outside.write_text("rahasia luar root\n")
            os.symlink(outside, dst / "link-keluar.txt")
            r = check(dst)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("SYMLINK link-keluar.txt ->", r.stdout)
            self.assertNotIn("EKSTRA tak terdaftar link-keluar.txt",
                             r.stdout)

    def test_generate_refuses_symlink_no_write(self):
        with tempfile.TemporaryDirectory() as td:
            dst = copy_repo(td)
            manifest = dst / "docs/VERIFICATION-manifest.json"
            before = manifest.read_bytes()
            os.symlink("README.md", dst / "link-valid.md")
            r = subprocess.run(
                [sys.executable, "scripts/verify_release.py"],
                cwd=dst, capture_output=True, text=True)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("GENERATE DITOLAK", r.stdout)
            self.assertEqual(manifest.read_bytes(), before)

    def test_pyc_symlink_in_pycache_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            dst = copy_repo(td)
            cache = dst / "aether_prompt_optimizer/__pycache__"
            cache.mkdir(exist_ok=True)
            os.symlink("/etc/hostname", cache / "evil.cpython-312.pyc")
            r = check(dst)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("SYMLINK aether_prompt_optimizer/__pycache__/"
                          "evil.cpython-312.pyc", r.stdout)

    def test_forbidden_root_name_symlink_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            dst = copy_repo(td)
            os.symlink("/etc", dst / "build")
            r = check(dst)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("SYMLINK build -> /etc", r.stdout)

    def test_fifo_rejected_and_broken_manifest_symlink(self):
        with tempfile.TemporaryDirectory() as td:
            dst = copy_repo(td)
            os.mkfifo(dst / "fifo-extra")
            r = check(dst)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("NONREGULER fifo-extra", r.stdout)
        with tempfile.TemporaryDirectory() as td:
            dst = copy_repo(td)
            manifest = dst / "docs/VERIFICATION-manifest.json"
            manifest.unlink()
            os.symlink("tidak-ada.json", manifest)
            r = check(dst)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("SYMLINK/HILANG docs/VERIFICATION-manifest.json",
                          r.stdout)
            self.assertNotIn("Traceback", r.stderr)

    def test_check_writes_no_bytecode(self):
        with tempfile.TemporaryDirectory() as td:
            dst = copy_repo(td)
            r = check(dst)
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertEqual(list(dst.rglob("*.pyc")), [])

    def test_nonregular_in_exclusion_zones_rejected(self):
        for rel in ("build", "aether_prompt_optimizer.egg-info",
                    "aether_prompt_optimizer/__pycache__/evil.pyc",
                    "build/fifo-di-dalam"):
            with tempfile.TemporaryDirectory() as td:
                dst = copy_repo(td)
                target = dst / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                os.mkfifo(target)
                r = check(dst)
                self.assertEqual(r.returncode, 1, rel + r.stdout)
                self.assertIn(f"NONREGULER {rel}", r.stdout)


class CleanInstallLogCurrent(unittest.TestCase):
    def test_log_matches_package_version_and_manifest(self):
        log = (ROOT / "docs/CLEAN-INSTALL.md").read_text()
        self.assertIn(f"v{pkg.__version__}", log)
        self.assertNotIn("v1.3.0 (Cycle 003)", log)
        manifest = json.loads(
            (ROOT / "docs/VERIFICATION-manifest.json").read_text())
        self.assertEqual(manifest["version"], pkg.__version__)
        self.assertIn("docs/CLEAN-INSTALL.md", manifest["files_sha256"])
        self.assertIn("tests/test_cycle006.py", manifest["files_sha256"])


if __name__ == "__main__":
    unittest.main()
