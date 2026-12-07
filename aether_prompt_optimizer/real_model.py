"""Harness benchmark LLM nyata — siap jalan, tanpa kredensial dibundel.

Cycle 002 P2-5: tidak ada akses model berbayar/kredensial baru. Harness
ini menetapkan protokol SEBELUM eksperimen: varian raw/manual/heuristic/
AETHER/external, konfigurasi tetap, holdout TIDAK terpublikasi sebelum
evaluasi (disediakan pemanggil dari berkas lokal), slot kalibrasi manusia,
dan aturan keputusan LCB95 > delta yang dikunci di muka. Jalankan hanya
dengan model_fn nyata milik pemanggil; tanpa itu hasilnya penahan jujur,
bukan angka karangan.
"""
from __future__ import annotations
import hashlib, json, math, statistics
from dataclasses import dataclass, field
from typing import Callable, Optional

VARIANTS = ("raw", "manual", "heuristic", "aether", "external")


@dataclass
class RealModelProtocol:
    model_id: str
    delta: float = 0.05            # practical effect minimum, dikunci muka
    temperature: float = 0.0
    max_tokens: int = 512
    seed: int = 42
    repeats: int = 3
    human_calibration_n: int = 30  # slot label manusia untuk judge

    def fingerprint(self) -> str:
        return hashlib.sha256(json.dumps(
            self.__dict__, sort_keys=True).encode()).hexdigest()


def lcb95(diffs: list[float]) -> float:
    """Lower confidence bound 95% (normal approx) selisih berpasangan."""
    if len(diffs) < 2:
        return float("-inf")
    mean = statistics.mean(diffs)
    se = statistics.stdev(diffs) / math.sqrt(len(diffs))
    return mean - 1.645 * se


def run_real_model_benchmark(tasks: list[dict], *,
                             model_fn: Optional[Callable] = None,
                             scorer_fn: Optional[Callable] = None,
                             protocol: Optional[RealModelProtocol] = None,
                             human_labels: Optional[dict] = None) -> dict:
    """tasks: [{id, input, expected, prompts:{raw,manual,heuristic,
    aether,external}}] dari holdout tak terpublikasi pemanggil.
    Tanpa model_fn/scorer_fn -> penahan akses model nyata."""
    protocol = protocol or RealModelProtocol(model_id="BELUM-DITENTUKAN")
    if model_fn is None or scorer_fn is None:
        return {"status": "BLOCKED",
                "blocker": "akses model nyata belum tersedia (tanpa "
                           "kredensial/berbayar baru); harness siap jalan",
                "protocol": protocol.__dict__,
                "protocol_fingerprint": protocol.fingerprint(),
                "decision_rule": "LCB95(aether-raw) > delta dan "
                                 "LCB95(aether-manual) > 0",
                "variants": list(VARIANTS),
                "human_calibration_slot": protocol.human_calibration_n}
    rows = []
    for task in tasks:
        for variant in VARIANTS:
            prompt = task["prompts"].get(variant)
            if prompt is None:
                continue
            scores = []
            for _ in range(protocol.repeats):
                out = model_fn(prompt, task, protocol)
                scores.append(float(scorer_fn(out, task)))
            rows.append({"task_id": task["id"], "variant": variant,
                         "mean_score": round(statistics.mean(scores), 4),
                         "repeats": protocol.repeats})
    by_task: dict[str, dict] = {}
    for r in rows:
        by_task.setdefault(r["task_id"], {})[r["variant"]] = r["mean_score"]
    def diffs(a, b):
        return [v[a] - v[b] for v in by_task.values() if a in v and b in v]
    d_raw, d_manual = diffs("aether", "raw"), diffs("aether", "manual")
    calib = None
    if human_labels:
        agree = [1.0 if human_labels.get(r["task_id"]) is not None else 0.0
                 for r in rows if r["variant"] == "aether"]
        calib = {"labeled": int(sum(agree)),
                 "slot": protocol.human_calibration_n}
    passed = (lcb95(d_raw) > protocol.delta and lcb95(d_manual) > 0)
    return {"status": "PASS" if passed else "FAIL",
            "protocol": protocol.__dict__,
            "protocol_fingerprint": protocol.fingerprint(),
            "lcb95_aether_minus_raw": round(lcb95(d_raw), 4),
            "lcb95_aether_minus_manual": round(lcb95(d_manual), 4),
            "delta": protocol.delta, "paired_n": len(d_raw),
            "human_calibration": calib, "rows": rows}
