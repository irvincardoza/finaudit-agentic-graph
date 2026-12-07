"""Experiment configuration (TOML, stdlib tomllib)."""
from __future__ import annotations

import os
import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from ..models.openrouter import ModelConfig
from ..util import hash_obj

VALID_UNIVERSE = ("declared", "gold_present", "gold_or_pred_present")


@dataclass
class ExperimentConfig:
    name: str
    dataset_dir: str
    tasks: list[str]
    mode: str  # "formal" | "development"
    split: str | None
    max_examples_per_task: int | None
    example_ids: list[str] | None
    dataset_version: str
    selection_seed: int
    parse_mode: str
    invalid_policy: str
    class_universe: str
    rouge_primary_stemmer: bool
    model: ModelConfig
    pricing: dict[str, Any] | None
    max_requests: int | None
    max_cost_usd: float | None
    repair_enabled: bool
    output_dir: str
    evidence_method: str = "baseline"  # [experiment] method = baseline | structured_facts | facts_format_control (evidence presentation; same instructions and output contract). Renamed from cfg.method when merging with the AuditProc MethodConfig
    raw: dict[str, Any] = field(default_factory=dict)
    method: Any = None  # method.pipeline.MethodConfig; "baseline" when the [method] table is absent

    def eval_settings(self) -> dict[str, Any]:
        return {"invalid_policy": self.invalid_policy, "class_universe": self.class_universe,
                "rouge_primary_stemmer": self.rouge_primary_stemmer, "rouge_stemmer_settings": [False, True],
                "parse_mode": self.parse_mode}

    def config_hash(self) -> str:
        return hash_obj({k: v for k, v in self.raw.items() if k != "secrets"})


def load_config(path: Path | str, model_override: str | None = None) -> ExperimentConfig:
    raw = tomllib.loads(Path(path).read_text(encoding="utf-8"))
    e, m = raw.get("experiment", {}), dict(raw.get("model", {}))
    model_id = model_override or os.environ.get("OPENROUTER_MODEL") or m.pop("model", "") or ""
    m.pop("model", None)
    prov = m.pop("provider", {"allow_fallbacks": False})
    mc = ModelConfig(model=model_id, provider=prov, **m) if model_id else None
    cfg = ExperimentConfig(
        name=e["name"], dataset_dir=e["dataset_dir"], tasks=list(e.get("tasks", ["task1", "task2", "task3"])),
        mode=e.get("mode", "formal"), split=e.get("split") or None,
        max_examples_per_task=e.get("max_examples_per_task"), example_ids=list(e["example_ids"]) if e.get("example_ids") else None,
        dataset_version=e.get("dataset_version", "unversioned"), selection_seed=int(e.get("selection_seed", 13)),
        parse_mode=e.get("parse_mode", "strict"), invalid_policy=e.get("invalid_policy", "count_as_wrong"),
        class_universe=e.get("class_universe", "declared"), rouge_primary_stemmer=bool(e.get("rouge_primary_stemmer", False)),
        model=mc,  # type: ignore[arg-type]
        pricing=raw.get("pricing") or None, max_requests=raw.get("limits", {}).get("max_requests"),
        max_cost_usd=raw.get("limits", {}).get("max_cost_usd"), repair_enabled=bool(raw.get("repair", {}).get("enabled", False)),
        output_dir=e.get("output_dir", "runs"), evidence_method=e.get("method", "baseline"), raw=raw,
    )
    from ..method.pipeline import MethodConfig
    cfg.method = MethodConfig(**raw.get("method", {}))
    if cfg.mode not in ("formal", "development"):
        raise ValueError("experiment.mode must be 'formal' or 'development'")
    if cfg.class_universe not in VALID_UNIVERSE:
        raise ValueError(f"class_universe must be one of {VALID_UNIVERSE}")
    if cfg.parse_mode not in ("strict", "fence_tolerant", "lenient"):
        raise ValueError("parse_mode must be strict|fence_tolerant|lenient")
    from ..methods.structured_facts import METHODS
    if cfg.evidence_method not in METHODS:
        raise ValueError(f"experiment.method must be one of {METHODS}")
    return cfg
