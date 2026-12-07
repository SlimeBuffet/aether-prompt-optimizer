"""Generate tabel adopsi REGISTRY-SUMMARY dari adoption-matrix.csv.

Sumber kebenaran tunggal = matrix; summary tidak diedit tangan untuk
angka adopsi (Cycle 002 P1-4 rekonsiliasi)."""
import collections, csv, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent

def adoption_table() -> str:
    rows = list(csv.DictReader(open(ROOT / "docs/adoption-matrix.csv")))
    counts = collections.Counter(r["adopsi"] for r in rows)
    lines = ["| Keputusan | Jumlah |", "|---|---:|"]
    for key in sorted(counts):
        lines.append(f"| {key} | {counts[key]} |")
    lines.append(f"| **Total** | **{len(rows)}** |")
    return "\n".join(lines)

if __name__ == "__main__":
    path = ROOT / "docs/REGISTRY-SUMMARY.md"
    text = path.read_text()
    table = adoption_table()
    text = re.sub(r"## Adopsi 48 repo inti\n.*?\nDetail per repo",
                  "## Adopsi 48 repo inti\n\n"
                  "Tabel ini di-generate dari adoption-matrix.csv oleh "
                  "scripts/generate_registry_summary.py (jangan edit tangan).\n\n"
                  + table + "\n\nDetail per repo", text, flags=re.S)
    path.write_text(text)
    print(table)
