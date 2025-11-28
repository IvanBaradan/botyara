from __future__ import annotations

import httpx
from loguru import logger


class WebSearchService:
    """Simple HTTP-based search stub."""

    def __init__(self) -> None:
        self._client = httpx.Client(timeout=10.0)

    def search(self, query: str) -> str:
        logger.info("Searching the web for '{}'", query)
        # In a real scenario you would call a search API (SerpAPI, Tavily, etc.)
        # Here we only simulate the flow.
        return f"Результаты поиска для '{query}' будут показаны позже."


