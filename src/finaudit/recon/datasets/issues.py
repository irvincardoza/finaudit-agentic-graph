from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass
class Issue:
    severity: str  # "error" | "warning" | "info"
    code: str
    ref: str  # id of the record concerned
    message: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def errors(issues: list[Issue]) -> list[Issue]:
    return [i for i in issues if i.severity == "error"]
