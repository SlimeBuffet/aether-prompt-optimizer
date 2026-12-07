"""Seleksi Pareto multi-objektif 6 dimensi untuk kandidat prompt.

Dimensi (semua dimaksimalkan, skala 0..1): quality, reasoning, security,
efficiency, robustness, statistical. Terinspirasi seleksi Pareto reflektif
(GEPA) — implementasi orisinal: dominasi, non-dominated sorting, crowding
distance, dan skor berbobot hanya untuk memilih di dalam frontier.
"""
from __future__ import annotations
import hashlib, math
from dataclasses import dataclass, field

DIMENSIONS = ("quality", "reasoning", "security",
              "efficiency", "robustness", "statistical")

# Provenance tiap dimensi (Cycle 002 P0-2): sumber data + metodologi.
# Dimensi proxy TIDAK diklaim pengukuran empiris independen.
DIMENSION_PROVENANCE = {
    "quality": {"source": "task_score scorer independen bila diberikan, "
                          "selain itu lint heuristik struktur",
                "method": "task outcome 0..1 atau lint/100 (proxy)",
                "empirical": "hanya bila task_score diberikan"},
    "reasoning": {"source": "lint structure+constraints (proxy)",
                  "method": "rata-rata dua dimensi lint/100",
                  "empirical": "tidak"},
    "security": {"source": "probe statis + gate invarian",
                 "method": "probe_score/100, 0.1 bila gate gagal",
                 "empirical": "tidak (bukan serangan model nyata)"},
    "efficiency": {"source": "cache-proxy prefix + conciseness + token",
                   "method": "rata-rata lint cache/conciseness x penalti token",
                   "empirical": "tidak (bukan telemetry provider)"},
    "robustness": {"source": "output-schema validity bila output diberikan, "
                             "selain itu lint specificity+format (proxy)",
                   "method": "validasi skema output atau rata-rata lint/100",
                   "empirical": "hanya bila output diberikan"},
    "statistical": {"source": "bukti eval eksternal disuntik pemanggil",
                    "method": "nilai 0..1 apa adanya; default 0.5 = tak ada bukti",
                    "empirical": "hanya bila disuntik dari benchmark"},
}


@dataclass(frozen=True)
class ScoreRecord:
    """Provenance satu skor: nilai + sumber + metode + artefak + dataset
    + status bukti. Skor tanpa provenance tidak diklaim empiris."""
    score: float
    source: str
    method: str
    artifact_hash: str
    dataset_id: str
    evidence_status: str  # empirical | proxy | unverified

    def __post_init__(self):
        if isinstance(self.score, (bool, str)):
            raise ValueError("score harus bilangan, bukan bool/str")
        v = float(self.score)
        if not math.isfinite(v) or not 0.0 <= v <= 1.0:
            raise ValueError(f"score harus finite 0..1: {v!r}")
        object.__setattr__(self, "score", v)
        for f in ("source", "method", "artifact_hash", "dataset_id",
                  "evidence_status"):
            if not str(getattr(self, f)).strip():
                raise ValueError(f"ScoreRecord.{f} wajib terisi")
        import re as _re
        if not _re.fullmatch(r"[0-9a-f]{64}", str(self.artifact_hash)):
            raise ValueError("artifact_hash harus SHA-256 hex 64 karakter")
        if self.evidence_status not in ("empirical", "proxy", "unverified"):
            raise ValueError(f"evidence_status tak dikenal: {self.evidence_status}")

    def to_dict(self):
        return dict(self.__dict__)


def validate_score_value(value, label="scorer") -> float:
    if isinstance(value, (bool, str)) or value is None or \
            isinstance(value, (list, tuple, set)):
        raise ValueError(f"{label} harus bilangan, bukan {type(value).__name__}")
    if isinstance(value, dict):
        try:
            value = ScoreRecord(**{k: value[k] for k in
                                   ("score", "source", "method",
                                    "artifact_hash", "dataset_id",
                                    "evidence_status")})
        except KeyError as exc:
            raise ValueError(f"{label} ScoreRecord tidak lengkap: {exc}") from exc
    v = float(value.score if isinstance(value, ScoreRecord) else value)
    if not math.isfinite(v) or not 0.0 <= v <= 1.0:
        raise ValueError(f"{label} harus finite 0..1, diterima {v!r}")
    return v


@dataclass(frozen=True)
class Candidate:
    name: str
    scores: dict[str, float]
    prompt: str | None = None  # None=scores-only; "" eksplisit=ditolak
    score_records: dict = field(default_factory=dict)

    def __post_init__(self):
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("nama kandidat harus str non-kosong")
        extra = [d for d in self.scores if d not in DIMENSIONS]
        if extra:
            raise ValueError(f"Kandidat {self.name}: dimensi ekstra {extra}")
        missing = [d for d in DIMENSIONS if d not in self.scores]
        if missing:
            raise ValueError(f"Kandidat {self.name}: dimensi hilang {missing}")
        for d in DIMENSIONS:
            object.__setattr__(self, "scores", dict(self.scores))
            self.scores[d] = validate_score_value(
                self.scores[d], f"Kandidat {self.name}.{d}")
        records = {}
        for d, rec in (self.score_records or {}).items():
            if d not in DIMENSIONS:
                raise ValueError(f"score_records dimensi tak dikenal: {d}")
            # Rekonstruksi selalu: mutasi pasca-konstruksi tervalidasi ulang.
            r = ScoreRecord(**(rec.to_dict() if isinstance(rec, ScoreRecord)
                               else rec))
            if abs(r.score - self.scores[d]) > 1e-9:
                raise ValueError(
                    f"score_records[{d}]={r.score} != scores[{d}]={self.scores[d]}")
            records[d] = r
        object.__setattr__(self, "score_records", records)

    def score_provenance(self) -> dict:
        _revalidate(self)
        out = {}
        for d in DIMENSIONS:
            r = self.score_records.get(d)
            out[d] = (r.to_dict() if r else
                      {"score": self.scores[d], "source": "tidak dinyatakan",
                       "method": "tidak dinyatakan", "artifact_hash": "",
                       "dataset_id": "", "evidence_status": "unverified"})
        return out

    def to_dict(self):
        c = _revalidate(self)
        return {"name": c.name, "scores": dict(c.scores),
                "score_provenance": c.score_provenance()}


def _revalidate(c: Candidate) -> Candidate:
    return Candidate(c.name, dict(c.scores), c.prompt, dict(c.score_records))


def dominates(a: Candidate, b: Candidate) -> bool:
    a, b = _revalidate(a), _revalidate(b)
    """a mendominasi b: >= di semua dimensi dan > di minimal satu."""
    return (all(a.scores[d] >= b.scores[d] for d in DIMENSIONS)
            and any(a.scores[d] > b.scores[d] for d in DIMENSIONS))


def pareto_frontier(candidates: list[Candidate]) -> list[Candidate]:
    for c in candidates:
        _revalidate(c)
    return [c for c in candidates
            if not any(other is not c and dominates(other, c)
                       for other in candidates)]


def non_dominated_sort(candidates: list[Candidate]) -> list[list[Candidate]]:
    """Lapisan frontier bertingkat (layer 0 = Pareto-optimal)."""
    remaining, layers = list(candidates), []
    while remaining:
        front = pareto_frontier(remaining)
        layers.append(front)
        front_ids = {id(c) for c in front}
        remaining = [c for c in remaining if id(c) not in front_ids]
    return layers


def crowding_distance(front: list[Candidate]) -> dict[str, float]:
    """Jarak kerumunan NSGA-II: kandidat terisolasi lebih dipertahankan."""
    for c in front:
        _revalidate(c)
    if len({c.name for c in front}) != len(front):
        raise ValueError("nama kandidat duplikat di frontier")
    dist = {c.name: 0.0 for c in front}
    if len(front) <= 2:
        return {c.name: float("inf") for c in front}
    for d in DIMENSIONS:
        ordered = sorted(front, key=lambda c: c.scores[d])
        span = ordered[-1].scores[d] - ordered[0].scores[d] or 1.0
        dist[ordered[0].name] = dist[ordered[-1].name] = float("inf")
        for i in range(1, len(ordered) - 1):
            if dist[ordered[i].name] != float("inf"):
                dist[ordered[i].name] += (
                    ordered[i + 1].scores[d] - ordered[i - 1].scores[d]) / span
    return dist


def weighted_score(candidate: Candidate, weights: dict | None = None) -> float:
    candidate = _revalidate(candidate)
    w = {d: 1.0 for d in DIMENSIONS}
    if weights:
        unknown = set(weights) - set(DIMENSIONS)
        if unknown:
            raise ValueError(f"Dimensi bobot tak dikenal: {sorted(unknown)}")
        for k, v in weights.items():
            if isinstance(v, (bool, str)) or not math.isfinite(float(v)) \
                    or float(v) < 0:
                raise ValueError(f"bobot {k} harus finite >= 0: {v!r}")
        w.update(weights)
    total = sum(w.values())
    if total <= 0:
        raise ValueError("Total bobot harus positif")
    return round(sum(candidate.scores[d] * w[d] for d in DIMENSIONS) / total, 4)


def select(candidates: list[Candidate], weights: dict | None = None,
           k: int = 3, invariants=None, config_vars=None) -> dict:
    """Pilih k kandidat: layer Pareto dulu, lalu crowding + skor berbobot."""
    if not candidates:
        raise ValueError("Tidak ada kandidat")
    # Revalidasi: mutasi dict scores pasca-konstruksi tidak lolos seleksi.
    candidates = [Candidate(c.name, dict(c.scores), c.prompt,
                            dict(c.score_records)) for c in candidates]
    # Release gate fail-closed: kandidat berprompt pelanggar invarian
    # dikeluarkan sebelum seleksi, berapa pun skornya.
    from .security import release_gate
    rejected = [c.name for c in candidates
                if c.prompt is not None
                and (not c.prompt.strip()
                     or not release_gate(c.prompt, invariants,
                                         config_vars)["releasable"])]
    candidates = [c for c in candidates if c.name not in rejected]
    if not candidates:
        raise ValueError(f"Semua kandidat ditolak security gate: {rejected}")
    names = [c.name for c in candidates]
    if len(names) != len(set(names)):
        raise ValueError(f"nama kandidat duplikat: {sorted(names)}")
    if isinstance(k, bool) or not isinstance(k, int) or k <= 0:
        raise ValueError("k harus int > 0")
    layers = non_dominated_sort(candidates)
    chosen: list[Candidate] = []
    for layer in layers:
        if len(chosen) >= k:
            break
        dist = crowding_distance(layer)
        ordered = sorted(layer, key=lambda c: (
            -(dist[c.name] if dist[c.name] != float("inf") else 1e9),
            -weighted_score(c, weights), c.name))
        chosen.extend(ordered[:k - len(chosen)])
    frontier_names = {c.name for c in layers[0]}
    return {"rejected_security": rejected,
            "dimension_provenance": __import__("copy").deepcopy(
                DIMENSION_PROVENANCE),
            "frontier": sorted(frontier_names),
            "layers": [[c.name for c in layer] for layer in layers],
            "selected": [{"name": c.name, "scores": c.scores,
                          "score_provenance": c.score_provenance(),
                          "weighted": weighted_score(c, weights),
                          "on_frontier": c.name in frontier_names}
                         for c in chosen]}


def score_prompt_6d(prompt: str, *, name: str = "prompt",
                    statistical: float = 0.5,
                    task_score: float | None = None,
                    output: str | None = None,
                    invariants=None, config_vars=None,
                    dataset_id: str = "offline-proxy") -> Candidate:
    """Skor 6D PROXY offline dari lint+keamanan (dimensi bukan pengukuran
    empiris independen). statistical = bukti eval eksternal
    (0..1) yang disuntik pemanggil; default 0.5 = belum ada bukti, bukan klaim."""
    from .lint import lint_prompt
    from .security import security_report
    from .tokens import estimate_tokens
    lint = lint_prompt(prompt)
    dim = lint.dimensions
    sec = security_report(prompt, invariants=invariants,
                          config_vars=config_vars)
    tokens = estimate_tokens(prompt)
    robustness = ((dim["specificity_no_conflict"] + dim["format_spec"]) / 200)
    if output is not None:
        from .optimizer import _output_format_compliance
        robustness = _output_format_compliance(prompt, output)
    if task_score is not None:
        task_score = validate_score_value(task_score, "task_score")
    statistical = validate_score_value(statistical, "statistical")
    scores = {
        "quality": (task_score if task_score is not None
                    else lint.score / 100),
        "reasoning": (dim["structure"] + dim["constraints_criteria"]) / 200,
        "security": (dim["injection_safety"] / 100 + sec["probe_score"] / 100) / 2
                    if sec["gate_pass"] else 0.1,
        "efficiency": (dim["cache_friendliness"] + dim["conciseness"]) / 200
                      * (1.0 if tokens <= 800 else max(0.3, 800 / tokens)),
        "robustness": robustness,
        "statistical": statistical,
    }
    scores = {d: round(v, 4) for d, v in scores.items()}
    artifact = hashlib.sha256(prompt.encode("utf-8")).hexdigest()
    records = {}
    for d in DIMENSIONS:
        prov = DIMENSION_PROVENANCE[d]
        empirical = ((d == "quality" and task_score is not None) or
                     (d == "robustness" and output is not None))
        records[d] = ScoreRecord(
            scores[d], prov["source"], prov["method"], artifact,
            dataset_id, "empirical" if empirical else "proxy")
    return Candidate(name=name, scores=scores, prompt=prompt,
                     score_records=records)
