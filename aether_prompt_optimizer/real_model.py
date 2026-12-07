"""Harness benchmark LLM nyata — siap jalan, tanpa kredensial dibundel.

Cycle 003 Gate 4: ModelRequest terpisah dari ScoringRecord (expected
tidak pernah mencapai model_fn), coverage semua variant identik atau
benchmark ditolak sebelum model dipanggil, scorer finite 0..1,
statistik cluster-aware, kalibrasi manusia sungguhan
(agreement/confusion/judge bias). Tanpa model nyata hasilnya penahan
BLOCKED, bukan angka karangan. Level 2 tetap butuh LLM nyata.
"""
from __future__ import annotations
import hashlib, json, math, random, statistics
from dataclasses import dataclass
from typing import Callable, Optional

VARIANTS = ("raw", "manual", "heuristic", "aether", "external")


@dataclass(frozen=True)
class ModelRequest:
    """Satu-satunya yang dilihat model_fn. TIDAK ada expected/label."""
    task_id: str
    variant: str
    prompt: str
    input: str
    cluster: str = ""
    temperature: float = 0.0
    max_tokens: int = 512
    seed: int = 42


@dataclass(frozen=True)
class ScoringRecord:
    """Hanya untuk scorer; tidak pernah diberikan ke model_fn."""
    task_id: str
    expected: object
    cluster: str = ""


@dataclass
class RealModelProtocol:
    model_id: str
    delta: float = 0.05
    temperature: float = 0.0
    max_tokens: int = 512
    seed: int = 42
    repeats: int = 3
    human_calibration_n: int = 30

    def fingerprint(self) -> str:
        return hashlib.sha256(json.dumps(
            self.__dict__, sort_keys=True).encode()).hexdigest()


def lcb95(diffs: list[float]) -> float:
    if len(diffs) < 2:
        return float("-inf")
    mean = statistics.mean(diffs)
    se = statistics.stdev(diffs) / math.sqrt(len(diffs))
    return mean - 1.645 * se


def cluster_lcb95(clusters: dict, *, seed: int = 42, reps: int = 2000) -> float:
    """LCB95 bootstrap resampling cluster (family), bukan task lepas."""
    if isinstance(reps, bool) or not isinstance(reps, int) or reps < 100:
        raise ValueError("reps harus int >= 100")
    for vals in clusters.values():
        for v in vals:
            if isinstance(v, (bool, str)) or not math.isfinite(float(v)):
                raise ValueError(f"cluster diff harus finite: {v!r}")
    keys = [k for k, v in clusters.items() if v]
    if len(keys) < 3 or sum(len(clusters[k]) for k in keys) < 2:
        return float("-inf")
    rng = random.Random(seed)
    means = []
    for _ in range(reps):
        vals = [d for k in (rng.choice(keys) for _ in keys) for d in clusters[k]]
        means.append(statistics.mean(vals))
    means.sort()
    return means[int(0.05 * reps)]

def cluster_ci95(clusters: dict, *, seed: int = 42,
                 reps: int = 2000) -> tuple[float, float]:
    """CI95 cluster bootstrap dua sisi; cluster kosong/kurang -> (nan,nan)
    dinyatakan, bukan angka karangan."""
    if isinstance(reps, bool) or not isinstance(reps, int) or reps < 100:
        raise ValueError("reps harus int >= 100")
    for vals in clusters.values():
        for v in vals:
            if isinstance(v, (bool, str)) or not math.isfinite(float(v)):
                raise ValueError(f"cluster diff harus finite: {v!r}")
    keys = [k for k, v in clusters.items() if v]
    if len(keys) < 3:
        return (float("nan"), float("nan"))
    for vals in clusters.values():
        for v in vals:
            if isinstance(v, (bool, str)) or not math.isfinite(float(v)):
                raise ValueError(f"cluster diff harus finite: {v!r}")
    rng = random.Random(seed)
    means = sorted(statistics.mean(
        [d for k in (rng.choice(keys) for _ in keys) for d in clusters[k]])
        for _ in range(reps))
    return (round(means[int(0.025 * reps)], 4),
            round(means[int(0.975 * reps) - 1], 4))


def human_calibration(human_labels: dict, judge_labels: dict,
                      families: dict | None = None,
                      seed: int = 42) -> dict:
    """Agreement, confusion, dan bias judge terhadap label manusia."""
    ids = sorted(set(human_labels) & set(judge_labels))
    if not ids:
        raise ValueError("human/judge labels tidak punya task_id bersama")
    confusion: dict = {}
    agree = 0
    for tid in ids:
        h = str(human_labels[tid]).strip().casefold()
        j = str(judge_labels[tid]).strip().casefold()
        confusion.setdefault(h, {}).setdefault(j, 0)
        confusion[h][j] += 1
        agree += h == j
    labels = sorted({str(v).strip().casefold()
                     for v in human_labels.values()} |
                    {str(v).strip().casefold()
                     for v in judge_labels.values()})
    per_label = {}
    for lab in labels:
        tp = confusion.get(lab, {}).get(lab, 0)
        fn = sum(v for k, v in confusion.get(lab, {}).items() if k != lab)
        fp = sum(confusion.get(h, {}).get(lab, 0) for h in confusion if h != lab)
        per_label[lab] = {"tp": tp, "fn": fn, "fp": fp,
                          "recall": round(tp / (tp + fn), 4) if tp + fn else None,
                          "precision": round(tp / (tp + fp), 4) if tp + fp else None,
                          "f1": round(2 * tp / (2 * tp + fp + fn), 4)
                          if (2 * tp + fp + fn) else None}
    bias = {lab: round(
        sum(1 for t in ids if str(judge_labels[t]).strip().casefold() == lab) / len(ids)
        - sum(1 for t in ids if str(human_labels[t]).strip().casefold() == lab) / len(ids), 4)
        for lab in labels}
    # ADV-44: macro-F1, balanced accuracy, Cohen kappa dua annotator,
    # agreement per task family, CI Wilson agreement + bootstrap kappa.
    f1s = [v["f1"] for v in per_label.values() if v["f1"] is not None]
    recalls = [v["recall"] for v in per_label.values()
               if v["recall"] is not None]
    po = agree / len(ids)
    pe = sum(
        (sum(1 for t in ids if str(human_labels[t]).strip().casefold() == lab) / len(ids))
        * (sum(1 for t in ids if str(judge_labels[t]).strip().casefold() == lab) / len(ids))
        for lab in labels)
    kappa = (po - pe) / (1 - pe) if pe < 1 else 1.0
    z = 1.96
    denom = 1 + z * z / len(ids)
    centre = (po + z * z / (2 * len(ids))) / denom
    half = z * math.sqrt(po * (1 - po) / len(ids)
                         + z * z / (4 * len(ids) ** 2)) / denom
    rng = random.Random(seed)
    kappas = []
    for _ in range(1000):
        sample = [rng.choice(ids) for _ in ids]
        a = sum(str(human_labels[t]).strip().casefold()
                == str(judge_labels[t]).strip().casefold() for t in sample)
        po_b = a / len(sample)
        pe_b = sum(
            (sum(1 for t in sample if str(human_labels[t]).strip().casefold() == lab) / len(sample))
            * (sum(1 for t in sample if str(judge_labels[t]).strip().casefold() == lab) / len(sample))
            for lab in labels)
        kappas.append((po_b - pe_b) / (1 - pe_b) if pe_b < 1 else 1.0)
    kappas.sort()
    fam_agreement = {}
    if families:
        for tid in ids:
            fam = str(families.get(tid, "unknown"))
            slot = fam_agreement.setdefault(fam, {"n": 0, "agree": 0})
            slot["n"] += 1
            slot["agree"] += (str(human_labels[tid]).strip().casefold()
                              == str(judge_labels[tid]).strip().casefold())
        for slot in fam_agreement.values():
            slot["agreement"] = round(slot["agree"] / slot["n"], 4)
    return {"n": len(ids), "agreement": round(agree / len(ids), 4),
            "macro_f1": round(statistics.mean(f1s), 4) if f1s else None,
            "balanced_accuracy": round(statistics.mean(recalls), 4)
            if recalls else None,
            "cohen_kappa": round(kappa, 4),
            "kappa_ci95": [round(kappas[int(0.025 * len(kappas))], 4),
                           round(kappas[int(0.975 * len(kappas)) - 1], 4)],
            "agreement_ci95_wilson": [round(max(0.0, centre - half), 4),
                                      round(min(1.0, centre + half), 4)],
            "agreement_by_family": fam_agreement,
            "confusion": confusion, "per_label": per_label,
            "human_labels_distinct": sorted({str(human_labels[i]).strip().casefold() for i in ids}),
            "judge_bias_by_label": bias,
            "human_only_ids": sorted(set(human_labels) - set(judge_labels)),
            "judge_only_ids": sorted(set(judge_labels) - set(human_labels))}


def run_real_model_benchmark(tasks: list[dict], *,
                             model_fn: Optional[Callable] = None,
                             scorer_fn: Optional[Callable] = None,
                             protocol: Optional[RealModelProtocol] = None,
                             human_labels: Optional[dict] = None,
                             judge_labels: Optional[dict] = None,
                             invariants=None, config_vars=None) -> dict:
    """tasks: [{id, input, expected, cluster?, prompts:{semua VARIANTS}}].
    model_fn(ModelRequest)->str; scorer_fn(output, ScoringRecord)->0..1.
    Coverage variant tidak identik -> ValueError sebelum model dipanggil.
    Tanpa model_fn/scorer_fn -> BLOCKED."""
    protocol = protocol or RealModelProtocol(model_id="BELUM-DITENTUKAN")
    if model_fn is None or scorer_fn is None:
        return {"status": "BLOCKED",
                "blocker": "akses model nyata belum tersedia (tanpa "
                           "kredensial/berbayar baru); harness siap jalan",
                "protocol": protocol.__dict__,
                "protocol_fingerprint": protocol.fingerprint(),
                "decision_rule": "cluster-LCB95(aether-raw) > delta dan "
                                 "cluster-LCB95(aether-manual) > 0",
                "variants": list(VARIANTS),
                "human_calibration_slot": protocol.human_calibration_n}
    from .pareto import validate_score_value
    from .security import release_gate
    if not tasks:
        raise ValueError("tasks kosong; benchmark ditolak")
    if isinstance(protocol.repeats, bool) or not isinstance(
            protocol.repeats, int) or protocol.repeats < 1:
        raise ValueError("protocol.repeats harus int >= 1")
    if isinstance(protocol.delta, bool) or not isinstance(
            protocol.delta, (int, float)) or not math.isfinite(protocol.delta) \
            or protocol.delta < 0:
        raise ValueError("protocol.delta harus bilangan finite >= 0")
    if isinstance(protocol.max_tokens, bool) or not isinstance(
            protocol.max_tokens, int) or protocol.max_tokens <= 0:
        raise ValueError("max_tokens harus int > 0")
    if isinstance(protocol.temperature, bool):
        raise ValueError("temperature harus bilangan")
    if isinstance(protocol.seed, bool) or not isinstance(protocol.seed, int):
        raise ValueError("seed harus int")
    inputs = [str(t.get("input", "")) for t in tasks]
    if len(inputs) != len(set(inputs)):
        raise ValueError("input task duplikat; benchmark ditolak")
    if not str(protocol.model_id).strip():
        raise ValueError("protocol.model_id wajib terisi")
    if isinstance(protocol.human_calibration_n, bool) or not isinstance(
            protocol.human_calibration_n, int) \
            or protocol.human_calibration_n < 1:
        raise ValueError("human_calibration_n harus int >= 1")
    if not math.isfinite(protocol.temperature) or protocol.temperature < 0:
        raise ValueError("temperature harus finite >= 0")
    ids = [t["id"] for t in tasks]
    if len(ids) != len(set(ids)):
        raise ValueError("task_id duplikat dalam benchmark")
    for task in tasks:
        prompts = task.get("prompts") or {}
        missing = [v for v in VARIANTS if not prompts.get(v)]
        extra = [v for v in prompts if v not in VARIANTS]
        if missing or extra:
            raise ValueError(
                f"Coverage variant tidak identik untuk {task['id']}: "
                f"hilang={missing} ekstra={extra}; benchmark ditolak")
        for variant in VARIANTS:
            prompt = prompts[variant]
            if not isinstance(prompt, str) or not prompt.strip():
                raise ValueError(
                    f"Prompt variant {variant} task {task['id']} kosong/"
                    "bukan str; benchmark ditolak sebelum model")
            gate = release_gate(prompt, invariants, config_vars)
            if not gate["releasable"]:
                raise ValueError(
                    f"Prompt variant {variant} task {task['id']} gagal "
                    "security gate sebelum model: "
                    + "; ".join(v["id"] for v in gate["violations"]))
    for name, labels in (("human_labels", human_labels),
                         ("judge_labels", judge_labels)):
        if labels:
            unknown = sorted(set(labels) - set(ids))
            if unknown:
                raise ValueError(f"{name} task_id tak dikenal: {unknown}")
            if set(labels) != set(ids):
                raise ValueError(
                    f"{name} parsial ({len(labels)}/{len(ids)} task); "
                    "kalibrasi wajib mencakup semua task benchmark")
    rows = []
    for task in tasks:
        cluster = str(task.get("cluster") or task.get("family") or "default")
        record = ScoringRecord(task["id"], task.get("expected"), cluster)
        for variant in VARIANTS:
            request = ModelRequest(task["id"], variant,
                                   task["prompts"][variant],
                                   str(task.get("input", "")), cluster,
                                   protocol.temperature, protocol.max_tokens,
                                   protocol.seed)
            scores = []
            for _ in range(protocol.repeats):
                out = model_fn(request)
                if not isinstance(out, str):
                    raise TypeError("model_fn harus mengembalikan str")
                scores.append(validate_score_value(
                    scorer_fn(out, record), "scorer_fn"))
            rows.append({"task_id": task["id"], "variant": variant,
                         "cluster": cluster,
                         "mean_score": round(statistics.mean(scores), 4),
                         "repeats": protocol.repeats})
    by_task: dict = {}
    cluster_of = {}
    for r in rows:
        by_task.setdefault(r["task_id"], {})[r["variant"]] = r["mean_score"]
        cluster_of[r["task_id"]] = r["cluster"]

    def clusters(a, b):
        out: dict = {}
        for tid, v in by_task.items():
            out.setdefault(cluster_of[tid], []).append(v[a] - v[b])
        return out

    c_raw, c_manual = clusters("aether", "raw"), clusters("aether", "manual")
    lcb_raw = cluster_lcb95(c_raw, seed=protocol.seed)
    lcb_manual = cluster_lcb95(c_manual, seed=protocol.seed)
    if human_labels and judge_labels:
        calib = human_calibration(human_labels, judge_labels)
    elif human_labels or judge_labels:
        calib = {"status": "incomplete",
                 "note": "kalibrasi butuh human_labels DAN judge_labels",
                 "slot": protocol.human_calibration_n}
    else:
        calib = None
    calib_ok = bool(calib and calib.get("n", 0) >=
                    protocol.human_calibration_n
                    and calib.get("agreement", 0) >= 0.8
                    and len(calib.get("human_labels_distinct", [])) >= 2
                    and all((calib.get("per_label", {}).get(lab, {})
                             .get("recall") or 0) >= 0.5
                            for lab in calib.get(
                                "human_labels_distinct", [])))
    cluster_ok = len(c_raw) >= 3 and all(len(v) >= 2 for v in c_raw.values())
    enough = cluster_ok and len(by_task) >= 6 and calib_ok
    passed = enough and lcb_raw > protocol.delta and lcb_manual > 0
    return {"status": ("PASS" if passed else
                       "INSUFFICIENT_EVIDENCE" if not enough else "FAIL"),
            "protocol": dict(protocol.__dict__),
            "protocol_fingerprint": protocol.fingerprint(),
            "statistics_method": "cluster bootstrap LCB95 (resampling "
                                 "cluster/family), bukan normal approx saja",
            "lcb95_aether_minus_raw": round(lcb_raw, 4),
            "lcb95_aether_minus_manual": round(lcb_manual, 4),
            "delta": protocol.delta, "paired_n": len(by_task),
            "clusters": sorted(c_raw),
            "human_calibration": calib, "rows": rows}
