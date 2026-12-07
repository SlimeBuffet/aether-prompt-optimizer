"""AETHER Prompt Optimizer v1.4.0 — toolkit prompting orisinal, stdlib murni.

Gabungan teruji dari studi 48 repo inti prompting + registry 502 repo:
lint, IR kanonis bertier, router teknik, optimizer bergerbang keamanan,
seleksi Pareto 6D, probe injection, registry prompt berversi, adapter
opsional tanpa dependensi dibundel. Lihat docs/STUDY-48.md.
"""
from .lint import lint_prompt, format_lint, LintResult, Issue
from .compress import compress_prompt, CompressResult
from .cache_order import cache_order, batch_cache_estimate, CacheOrderResult
from .optimizer import (optimize, evaluate, ab_compare, OptimizeResult,
                        EvalResult, MockExecution, mock_execution)
from .templates import (reasoning_template, react_template, rag_template,
                        coding_template, image_template, video_template,
                        schema_template, validate_output, select_few_shot,
                        few_shot_template)
from .tokens import estimate_tokens
from .ir import (PromptIR, Segment, parse_prompt, render, compile_prompt,
                 compile_ir, compress_volatile, RenderedPrompt, compose_prompt)
from .router import (TECHNIQUES, TaskProfile, profile_task, recommend,
                     detect_conflicts)
from .pareto import (DIMENSIONS, Candidate, ScoreRecord, validate_score_value,
                     dominates, pareto_frontier,
                     non_dominated_sort, select as pareto_select,
                     weighted_score, score_prompt_6d)
from .security import (Invariant, Violation, check_invariants, passes_gate,
                       defenses_present, run_probes, security_report, PROBES,
                       release_gate, simulate_tool_actions, POLICY_HASH,
                       effective_policy, canonical_policy)
from .registry import (PromptRegistry, PromptRelease, parse_semver,
                       bump_semver, content_hash)
from .adapters import (ADAPTERS, AdapterUnavailable, list_adapters,
                       is_available, load_adapter, adapter_status,
                       OptionalDependencyRegistry, PromptTemplateAdapter,
                       REFERENCE_ONLY)
from .strategies import (OptimizationStrategy, HeuristicStrategy,
                         ReflectiveStrategy, FewShotSearchStrategy, STRATEGIES)
from .benchmark import run_benchmark
from .real_model import (RealModelProtocol, run_real_model_benchmark, lcb95,
                         ModelRequest, ScoringRecord, cluster_lcb95, cluster_ci95,
                         human_calibration)
from .ir import resolve_trust
from .redteam import (TAXONOMY, taxonomy, classify_attempt, mitigation_for,
                      run_redteam, osint_workflow, OsintSource,
                      synthetic_benchmark_manifest, AUTHORIZATION_CLASSES)
from .pareto import DIMENSION_PROVENANCE
from .cache_order import prefix_stability

__version__ = "1.4.0"
__all__ = ["lint_prompt", "format_lint", "LintResult", "Issue",
           "compress_prompt", "CompressResult", "cache_order",
           "batch_cache_estimate", "CacheOrderResult", "optimize",
           "evaluate", "ab_compare", "OptimizeResult", "EvalResult",
           "reasoning_template", "react_template", "rag_template",
           "coding_template", "image_template", "video_template",
           "schema_template", "validate_output", "select_few_shot",
           "few_shot_template", "estimate_tokens",
           "PromptIR", "Segment", "parse_prompt", "render", "compile_prompt",
           "compress_volatile", "TECHNIQUES", "TaskProfile", "profile_task",
           "recommend", "detect_conflicts", "DIMENSIONS", "Candidate",
           "dominates", "pareto_frontier", "non_dominated_sort",
           "pareto_select", "weighted_score", "score_prompt_6d",
           "Invariant", "Violation", "check_invariants", "passes_gate",
           "defenses_present", "run_probes", "security_report", "PROBES",
           "PromptRegistry", "PromptRelease", "parse_semver", "bump_semver",
           "content_hash", "ADAPTERS", "AdapterUnavailable", "list_adapters",
           "is_available", "load_adapter", "adapter_status",
           "OptionalDependencyRegistry", "PromptTemplateAdapter",
           "REFERENCE_ONLY", "OptimizationStrategy", "HeuristicStrategy",
           "ReflectiveStrategy", "FewShotSearchStrategy", "STRATEGIES",
           "run_benchmark", "prefix_stability", "release_gate", "effective_policy",
           "MockExecution", "mock_execution", "RenderedPrompt", "compile_ir",
           "ScoreRecord", "validate_score_value", "ModelRequest",
           "ScoringRecord", "cluster_lcb95", "human_calibration",
           "simulate_tool_actions", "POLICY_HASH", "RealModelProtocol",
           "run_real_model_benchmark", "lcb95", "resolve_trust",
           "DIMENSION_PROVENANCE", "compose_prompt", "canonical_policy",
           "cluster_ci95", "TAXONOMY", "taxonomy", "classify_attempt",
           "mitigation_for", "run_redteam", "osint_workflow", "OsintSource",
           "synthetic_benchmark_manifest", "AUTHORIZATION_CLASSES",
           "__version__"]
