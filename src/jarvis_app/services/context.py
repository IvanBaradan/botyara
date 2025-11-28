from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, Tuple

from dotenv import load_dotenv

from .settings import LLMSettings


@dataclass
class AppContext:
    """Shared container for configs, clients, and state."""

    settings: Dict[str, Any] = field(default_factory=dict)
    llm: LLMSettings = field(default_factory=LLMSettings)

    def __post_init__(self) -> None:
        load_dotenv(override=False)
        self.settings.setdefault("volume_range", (0, 15))
        self.llm.populate_from_env()

