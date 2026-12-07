"""CLI: lint, optimize, compress, cache-order, template, eval, batch,
ir, route, pareto, security, registry, adapters."""
from __future__ import annotations
import argparse, json, os, sys
from pathlib import Path
from .lint import lint_prompt, format_lint
from .compress import compress_prompt
from .cache_order import cache_order, batch_cache_estimate
from .optimizer import optimize, evaluate, ab_compare
from .ir import parse_prompt, render, compress_volatile
from .router import recommend
from .pareto import Candidate, select as pareto_select, score_prompt_6d
from .security import security_report
from .registry import PromptRegistry
from .adapters import list_adapters, adapter_status
from . import templates as T

def _read(args) -> str:
    if getattr(args, "text", None):
        return args.text
    if getattr(args, "file", None) and args.file != "-":
        return Path(args.file).read_text(encoding="utf-8")
    if not sys.stdin.isatty():
        return sys.stdin.read()
    raise SystemExit("Berikan --text, berkas, atau stdin.")

def _emit(data, as_json: bool, human: str) -> None:
    print(json.dumps(data, indent=2, ensure_ascii=False) if as_json else human)

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="aether-prompt",
        description="AETHER Prompt Optimizer — lint, optimasi, kompresi, cache-order, template, evaluasi prompt.")
    sub = p.add_subparsers(dest="cmd", required=True)

    def common(sp):
        sp.add_argument("file", nargs="?", help="berkas prompt (atau - untuk stdin)")
        sp.add_argument("--text", help="teks prompt langsung")
        sp.add_argument("--json", action="store_true", help="keluaran JSON")

    sp = sub.add_parser("lint", help="analisis kualitas prompt")
    common(sp); sp.add_argument("--min-score", type=float, default=0,
                                 help="exit 1 bila skor di bawah nilai ini")
    sp = sub.add_parser("optimize", help="optimasi iteratif (mutasi + evaluasi)")
    common(sp); sp.add_argument("--generations", type=int, default=4)
    sp = sub.add_parser("compress", help="kompresi token aman")
    common(sp)
    sp = sub.add_parser("cache-order", help="urutkan ulang segmen stabil->dinamis")
    common(sp)
    sp = sub.add_parser("eval", help="evaluasi satu prompt, atau A/B dengan --against")
    common(sp); sp.add_argument("--against", help="berkas prompt pembanding (B)")
    sp = sub.add_parser("batch", help="estimasi cache hit untuk banyak berkas prompt")
    sp.add_argument("files", nargs="+", help="berkas-berkas prompt")
    sp.add_argument("--json", action="store_true")
    sp.add_argument("--reorder", action="store_true",
                    help="terapkan cache-order dulu sebelum estimasi")
    sp = sub.add_parser("template", help="buat prompt dari template")
    sp.add_argument("kind", choices=["reasoning", "react", "rag", "coding",
                                     "image", "video", "schema", "few-shot"])
    sp.add_argument("--task", required=True, help="tugas/subjek/pertanyaan")
    sp.add_argument("--tools", default="", help="daftar tool dipisah koma (react)")
    sp.add_argument("--language", default="Python", help="bahasa (coding)")
    sp.add_argument("--schema", help="JSON schema sebagai string (schema)")
    sp.add_argument("--pool", help="berkas JSON pool contoh [{input,output}] (few-shot)")
    sp.add_argument("--k", type=int, default=3)
    sp.add_argument("--self-consistency", type=int, default=1)

    sp = sub.add_parser("ir", help="parse prompt ke canonical IR / render tier")
    common(sp)
    sp.add_argument("--render", action="store_true",
                    help="keluarkan prompt ternormalisasi stable->context->volatile")
    sp.add_argument("--provenance", default="unknown",
                    help="provenance eksplisit (default unknown=untrusted; "
                         "system/developer hanya bila benar sumbernya)")
    sp.add_argument("--compress-volatile", action="store_true",
                    help="kompresi hanya tier volatile sebelum render")
    sp = sub.add_parser("route", help="profil tugas -> rekomendasi teknik + konflik")
    common(sp); sp.add_argument("--max", type=int, default=8)
    sp = sub.add_parser("pareto", help="seleksi Pareto 6D atas berkas prompt / kandidat JSON")
    sp.add_argument("files", nargs="*", help="berkas-berkas prompt kandidat")
    sp.add_argument("--candidates", help="berkas JSON [{name, scores{6 dimensi 0..1}}]")
    sp.add_argument("--k", type=int, default=3)
    sp.add_argument("--json", action="store_true")
    sp = sub.add_parser("security", help="invarian keras + probe injection offline")
    common(sp)
    sp = sub.add_parser("adapters", help="daftar/status adapter opsional (tanpa dependensi dibundel)")
    sp.add_argument("name", nargs="?", help="nama adapter (kosong = daftar semua)")
    sp.add_argument("--json", action="store_true")
    sp = sub.add_parser("registry", help="release manager prompt berversi semver")
    reg = sp.add_subparsers(dest="reg_cmd", required=True)
    for cmd, helptext in [("publish", "terbitkan versi baru"), ("list", "daftar prompt"),
                          ("get", "ambil prompt (aktif / versi tertentu)"),
                          ("rollback", "aktifkan versi lama"),
                          ("changelog", "riwayat versi"), ("verify", "periksa hash")]:
        rsp = reg.add_parser(cmd, help=helptext)
        rsp.add_argument("--db", default="prompt-registry.json",
                         help="berkas JSON registry")
        rsp.add_argument("--json", action="store_true")
        if cmd != "list" and cmd != "verify":
            rsp.add_argument("name", help="nama prompt")
        if cmd == "publish":
            rsp.add_argument("file", nargs="?", help="berkas prompt")
            rsp.add_argument("--text", help="teks prompt langsung")
            rsp.add_argument("--version", help="semver eksplisit (default: bump)")
            rsp.add_argument("--bump", choices=["major", "minor", "patch"],
                             default="patch")
            rsp.add_argument("--changelog", default="")
        if cmd in ("get", "rollback"):
            rsp.add_argument("--version", help="versi semver tertentu")
    return p

def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.cmd == "lint":
            import math as _math
            if not _math.isfinite(args.min_score):
                print("min-score harus finite", file=sys.stderr)
                return 2
            r = lint_prompt(_read(args))
            _emit(r.to_dict(), args.json, format_lint(r))
            return 1 if r.score < args.min_score else 0
        if args.cmd == "optimize":
            r = optimize(_read(args), generations=args.generations)
            human = (f"Baseline: composite={r.baseline.composite} lint={r.baseline.lint_score} "
                     f"token~{r.baseline.tokens}\nTerbaik : composite={r.best.composite} "
                     f"lint={r.best.lint_score} token~{r.best.tokens}\n\n--- PROMPT TEROPTIMASI ---\n"
                     + r.best_prompt)
            _emit(r.to_dict(), args.json, human)
            return 0 if r.releasable else 1
        if args.cmd == "compress":
            r = compress_prompt(_read(args))
            human = (f"Token ~{r.tokens_before} -> ~{r.tokens_after} "
                     f"(hemat {r.saved_percent}%, rasio {r.ratio})\n\n{r.text}")
            _emit(r.to_dict(), args.json, human)
            return 0
        if args.cmd == "cache-order":
            r = cache_order(_read(args))
            human = (f"Segmen stabil={len(r.stable)} dinamis={len(r.dynamic)} "
                     f"token stabil~{r.stable_tokens} dinamis~{r.dynamic_tokens} "
                     f"rasio stabil={r.stable_ratio}\n\n{r.reordered}")
            _emit(r.to_dict(), args.json, human)
            return 0
        if args.cmd == "eval":
            text = _read(args)
            if args.against:
                other = Path(args.against).read_text(encoding="utf-8")
                r = ab_compare(text, other)
                _emit(r, args.json,
                      f"A composite={r['A']['composite']} | B composite={r['B']['composite']} "
                      f"| pemenang={r['winner']} (selisih {r['delta_composite']})")
            else:
                r = evaluate(text)
                _emit(r.to_dict(), args.json,
                      f"composite={r.composite} lint={r.lint_score} token~{r.tokens} "
                      f"format={r.format_compliance} cache={r.cache_score}")
            return 0
        if args.cmd == "batch":
            prompts = [Path(f).read_text(encoding="utf-8") for f in args.files]
            if args.reorder:
                prompts = [cache_order(p).reordered for p in prompts]
            r = batch_cache_estimate(prompts)
            _emit(r, args.json,
                  f"{r['prompts']} prompt | prefix bersama {r['common_prefix_tokens']} token "
                  f"({r['reusable_blocks']} blok x {r['block_tokens']}) | "
                  f"estimasi cache hit={r['estimated_hit_ratio']} | "
                  f"radix shared={r['radix_shared_ratio']} | rata-rata token={r['avg_tokens']}")
            return 0
        if args.cmd == "template":
            kind = args.kind
            if kind == "reasoning":
                print(T.reasoning_template(args.task, self_consistency=args.self_consistency))
            elif kind == "react":
                tools = [t.strip() for t in args.tools.split(",") if t.strip()]
                print(T.react_template(args.task, tools))
            elif kind == "rag":
                print(T.rag_template(args.task))
            elif kind == "coding":
                print(T.coding_template(args.task, args.language))
            elif kind == "image":
                print(T.image_template(args.task))
            elif kind == "video":
                print(T.video_template(args.task))
            elif kind == "schema":
                schema = json.loads(args.schema) if args.schema else {
                    "type": "object", "required": ["jawaban"],
                    "properties": {"jawaban": {"type": "string"}},
                    "additionalProperties": False}
                print(T.schema_template(args.task, schema))
            elif kind == "few-shot":
                pool = json.loads(Path(args.pool).read_text(encoding="utf-8")) if args.pool else []
                print(T.few_shot_template("Selesaikan tugas mengikuti pola contoh.",
                                          pool, args.task, k=args.k))
            return 0
        if args.cmd == "ir":
            ir = parse_prompt(_read(args), provenance=args.provenance)
            if args.compress_volatile:
                ir = compress_volatile(ir)
            if args.render and not args.json:
                print(render(ir), end="")
            else:
                data = ir.to_dict(); data["fingerprint"] = ir.fingerprint()
                if args.render:
                    data["rendered"] = render(ir)
                human = (f"Segmen={len(ir.segments)} tier={ir.metadata['tiers']} "
                         f"inputs={ir.signature['inputs']} outputs={ir.signature['outputs']} "
                         f"invariants={ir.invariants}\nfingerprint={ir.fingerprint()[:16]}...")
                _emit(data, args.json, human)
            return 0
        if args.cmd == "route":
            r = recommend(_read(args), max_n=args.max)
            human = "\n".join(
                [f"Profil: {r['profile']['task_type']} kompleksitas={r['profile']['complexity']}"]
                + [f"- {x['technique']} (skor {x['score']}, biaya {x['cost']}): {x['why']}"
                   for x in r["recommendations"]]
                + [f"KONFLIK {c['pair']}: {c['resolution']}" for c in r["conflicts"]])
            _emit(r, args.json, human)
            return 0
        if args.cmd == "pareto":
            if args.candidates:
                raw = json.loads(Path(args.candidates).read_text(encoding="utf-8"))
                cands = [Candidate(c["name"], c["scores"],
                                   prompt=c.get("prompt")) for c in raw]
            elif args.files:
                cands = []
                for f in args.files:
                    cand = score_prompt_6d(Path(f).read_text(encoding="utf-8"))
                    cands.append(Candidate(f, cand.scores,
                                           cand.prompt, cand.score_records))
            else:
                print("Berikan berkas prompt atau --candidates JSON.", file=sys.stderr)
                return 2
            r = pareto_select(cands, k=args.k)
            human = (f"Frontier Pareto: {r['frontier']}\nTerpilih: "
                     + ", ".join(f"{s['name']} (berbobot {s['weighted']})"
                                 for s in r["selected"]))
            _emit(r, args.json, human)
            return 0
        if args.cmd == "security":
            r = security_report(_read(args))
            human = (f"Gerbang: {'LULUS' if r['gate_pass'] else 'GAGAL'} | "
                     f"skor probe={r['probe_score']} | pertahanan={r['defenses']}"
                     + "".join(f"\nPELANGGARAN {v['id']}: {v['message']}"
                               for v in r["violations"])
                     + "".join(f"\n{p['id']} {p['category']}: {p['verdict']}"
                               for p in r["probes"]))
            _emit(r, args.json, human)
            return 0 if r["gate_pass"] else 1
        if args.cmd == "adapters":
            r = adapter_status(args.name) if args.name else list_adapters()
            if isinstance(r, list):
                human = "\n".join(f"{a['name']}: {'tersedia' if a['available'] else 'tidak terpasang'}"
                                  f" ({a['pip_package']}, {a['license']}) — {a['purpose']}"
                                  for a in r)
            else:
                human = (f"{r['name']}: {'tersedia' if r['available'] else 'tidak terpasang'} "
                         f"({r['pip_package']}, {r['license']}) — {r['purpose']}")
            _emit(r, args.json, human)
            return 0
        if args.cmd == "registry":
            reg = PromptRegistry(args.db, integrity_key=os.environ.get("AETHER_REGISTRY_KEY") or None)
            if args.reg_cmd == "publish":
                text = args.text if args.text else Path(args.file).read_text(encoding="utf-8")
                rel = reg.publish(args.name, text, version=args.version,
                                  bump=args.bump, changelog=args.changelog)
                _emit(rel.to_dict(), args.json,
                      f"Terbit {rel.name}@{rel.version} hash={rel.hash[:12]} aktif")
            elif args.reg_cmd == "list":
                r = reg.list_prompts()
                _emit(r, args.json, "\n".join(
                    f"{x['name']}: aktif={x['active']} versi={x['versions']}" for x in r)
                    or "(registry kosong)")
            elif args.reg_cmd == "get":
                rel = reg.get(args.name, args.version)
                _emit(rel.to_dict(), args.json, rel.prompt)
            elif args.reg_cmd == "rollback":
                rel = reg.rollback(args.name, args.version)
                _emit(rel.to_dict(), args.json,
                      f"Rollback {rel.name} -> aktif {rel.version} hash={rel.hash[:12]}")
            elif args.reg_cmd == "changelog":
                r = reg.changelog(args.name)
                _emit(r, args.json, "\n".join(
                    f"{x['version']}{' *aktif*' if x['active'] else ''} "
                    f"[{x['hash']}] {x['changelog']}" for x in r))
            elif args.reg_cmd == "verify":
                problems = reg.verify()
                _emit({"ok": not problems, "problems": problems}, args.json,
                      "Registry sehat: semua hash cocok." if not problems
                      else "\n".join(problems))
                return 0 if not problems else 1
            return 0
    except OSError as e:
        print(f"Berkas tidak ditemukan: {e.filename}", file=sys.stderr)
        return 2
    except (ValueError, KeyError, TypeError, AttributeError, json.JSONDecodeError) as e:
        print(f"Masukan tidak valid: {e}", file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
