"""AuditGraph v2 (AG2): account-hub filing graphs with ID-anchored LLM indexing and claim-centred serialization.

Spec: docs/recon/method/AUDITGRAPH_V2.md. v1 (src/finaudit/recon/graph/) is unchanged so already-reported runs stay reproducible.
"""
from __future__ import annotations

from ..util import hash_obj
from .vocab import AG2_VERSION, vocab_hash


def ag2_hash() -> str:
    from .extract import extract_template_hash
    from .render import render_hash
    from .spine import spine_config_hash
    from .verify import REPAIR
    return hash_obj({"v": AG2_VERSION, "vocab": vocab_hash(), "extract": extract_template_hash(), "render": render_hash(),
                     "spine": spine_config_hash(), "repair": REPAIR})


__all__ = ["AG2_VERSION", "ag2_hash", "vocab_hash"]
