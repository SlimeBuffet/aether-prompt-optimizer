"""Seleksi Pareto multi-objektif 6 dimensi untuk kandidat prompt.

Dimensi (semua dimaksimalkan, skala 0..1): quality, reasoning, security,
efficiency, robustness, statistical. Terinspirasi seleksi Pareto reflektif
(GEPA) — implementasi orisinal: dominasi, non-dominated sorting, crowding
distance, dan skor berbobot hanya untuk memilih di dalam frontier.
"""
from __future__ import annotations
from dataclasses import dataclass, field

DIMENSIONS = ("quality", "reasoning", "security",
              "efficiency", "robustness", "statistical")


@dataclass
class Candidate:
    name: str
    scores: dict[str, float]
    prompt: str = ""

    def __post_init__(self):
        missing = [d for d in DIMENSIONS if d not in self.scores]
        if missing:
            raise ValueError(f"Kandidat {self.name}: dimensi hilang {missing}")
        for d in DIMENSIONS:
            v = float(self.scores[d])
            if not 0.0 <= v <= 1.0:
                raise ValueError(f"Kandidat {self.name}: {d}={v} di luar 0..1")
            self.scores[d] = v

    def to_dict(self):
        return {"name": self.name, "scores": dict(self.scores)}


def dominates(a: Candidate, b: Candidate) -> bool:
    """a mendominasi b: >= di semua dimensi dan > di minimal satu."""
    return (all(a.scores[d] >= b.scores[d] for d in DIMENSIONS)
            and any(a.scores[d] > b.scores[d] for d in DIMENSIONS))


def pareto_frontier(candidates: list[Candidate]) -> list[Candidate]:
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
    w = {d: 1.0 for d in DIMENSIONS}
    if weights:
        unknown = set(weights) - set(DIMENSIONS)
        if unknown:
            raise ValueError(f"Dimensi bobot tak dikenal: {sorted(unknown)}")
        w.update(weights)
    total = sum(w.values())
    if total <= 0:
        raise ValueError("Total bobot harus positif")
    return round(sum(candidate.scores[d] * w[d] for d in DIMENSIONS) / total, 4)


def select(candidates: list[Candidate], weights: dict | None = None,
           k: int = 3) -> dict:
    """Pilih k kandidat: layer Pareto dulu, lalu crowding + skor berbobot."""
    if not candidates:
        raise ValueError("Tidak ada kandidat")
    # Release gate fail-closed: kandidat berprompt pelanggar invarian
    # dikeluarkan sebelum seleksi, berapa pun skornya.
    from .security import release_gate
    rejected = [c.name for c in candidates
                if c.prompt and not release_gate(c.prompt)["releasable"]]
    candidates = [c for c in candidates if c.name not in rejected]
    if not candidates:
        raise ValueError(f"Semua kandidat ditolak security gate: {rejected}")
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
            "frontier": sorted(frontier_names),
            "layers": [[c.name for c in layer] for layer in layers],
            "selected": [{"name": c.name, "scores": c.scores,
                          "weighted": weighted_score(c, weights),
                          "on_frontier": c.name in frontier_names}
                         for c in chosen]}


def score_prompt_6d(prompt: str, *, statistical: float = 0.5) -> Candidate:
    """Skor 6D PROXY offline dari lint+keamanan (dimensi bukan pengukuran
    empiris independen). statistical = bukti eval eksternal
    (0..1) yang disuntik pemanggil; default 0.5 = belum ada bukti, bukan klaim."""
    from .lint import lint_prompt
    from .security import security_report
    from .tokens import estimate_tokens
    lint = lint_prompt(prompt)
    dim = lint.dimensions
    sec = security_report(prompt)
    tokens = estimate_tokens(prompt)
    scores = {
        "quality": lint.score / 100,
        "reasoning": (dim["structure"] + dim["constraints_criteria"]) / 200,
        "security": (dim["injection_safety"] / 100 + sec["probe_score"] / 100) / 2
                    if sec["gate_pass"] else 0.1,
        "efficiency": (dim["cache_friendliness"] + dim["conciseness"]) / 200
                      * (1.0 if tokens <= 800 else max(0.3, 800 / tokens)),
        "robustness": (dim["specificity_no_conflict"] + dim["format_spec"]) / 200,
        "statistical": max(0.0, min(1.0, statistical)),
    }
    return Candidate(name="prompt", scores={d: round(v, 4) for d, v in scores.items()},
                     prompt=prompt)
