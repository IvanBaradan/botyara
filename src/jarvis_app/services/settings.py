from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass
class LLMSettings:
    api_key: str | None = None
    base_url: str | None = "https://api.deepseek.com"
    model: str = "deepseek-chat"
    temperature: float = 0.2

    def populate_from_env(self) -> None:
        """Load missing values from environment variables."""
        self.api_key = self.api_key or os.getenv("OPENAI_API_KEY")
        self.base_url = os.getenv("OPENAI_BASE_URL", self.base_url)
        self.model = os.getenv("OPENAI_MODEL", self.model)
        temp = os.getenv("OPENAI_TEMPERATURE")
        if temp:
            try:
                self.temperature = float(temp)
            except ValueError:
                pass

