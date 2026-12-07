"""Demo library: python examples/demo.py (dari root repo)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from aether_prompt_optimizer import (lint_prompt, format_lint, optimize,
                                     compress_prompt, cache_order,
                                     batch_cache_estimate, select_few_shot)

before = Path(__file__).with_name("prompt_sebelum.txt").read_text(encoding="utf-8")
print("=== LINT SEBELUM ===")
print(format_lint(lint_prompt(before)))
print("\n=== OPTIMIZE ===")
r = optimize(before)
print(f"composite {r.baseline.composite} -> {r.best.composite}; "
      f"lint {r.baseline.lint_score} -> {r.best.lint_score}")
print(r.best_prompt)
print("\n=== COMPRESS ===")
c = compress_prompt(before)
print(f"token ~{c.tokens_before} -> ~{c.tokens_after} (hemat {c.saved_percent}%)")
print("\n=== CACHE BATCH ===")
prompts = [cache_order(before.replace("abc-123", f"id-{i}")).reordered for i in range(4)]
print(batch_cache_estimate(prompts))
print("\n=== FEW-SHOT TF-IDF ===")
pool = [{"input": "kucing makan ikan", "output": "hewan"},
        {"input": "saham naik di bursa", "output": "finansial"}]
print(select_few_shot(pool, "harga saham bursa", k=1))
