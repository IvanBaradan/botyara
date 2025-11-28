from __future__ import annotations

from loguru import logger
from ..services.context import AppContext
from .llm_client import LLMClient, LLMUnavailableError
from .types import Plan


class AIOrchestrator:
    """Thin wrapper around LLM or rules to decide which action to run."""

    def __init__(self, context: AppContext) -> None:
        self._context = context
        self._llm = LLMClient(context=context)

    def plan(self, text: str) -> Plan:
        logger.debug("Generating plan for {}", text)
        if self._llm.enabled:
            try:
                return self._llm.generate_plan(text)
            except LLMUnavailableError as exc:
                logger.warning("LLM unavailable: {}", exc)
            except Exception as exc:  # noqa: BLE001
                logger.error("LLM planning failed, fallback in use: {}", exc)
        return self._fallback_plan(text)

    @staticmethod
    def _extract_number(text: str) -> int:
        for token in text.split():
            if token.isdigit():
                return int(token)
        return 5

    def _fallback_plan(self, text: str) -> Plan:
        lowered = text.lower()
        if "громче" in lowered or "увелич" in lowered:
            return Plan(intent="adjust_volume_relative", payload={"delta": 1})
        if "тише" in lowered or "уменьш" in lowered or "потише" in lowered:
            return Plan(intent="adjust_volume_relative", payload={"delta": -1})
        if "выключи звук" in lowered or "mute" in lowered:
            return Plan(intent="mute_volume")
        if "включи звук" in lowered or "unmute" in lowered:
            return Plan(intent="unmute_volume")
        if "volume" in lowered or "громк" in lowered:
            return Plan(intent="adjust_volume", payload={"level": self._extract_number(lowered)})
        if "vpn" in lowered:
            enabled = "off" not in lowered and "выключ" not in lowered
            return Plan(intent="toggle_vpn", payload={"enabled": enabled})
        if "open" in lowered or "открой" in lowered:
            return Plan(intent="launch_app", payload={"package": "com.example.app"})
        if "закрой" in lowered or "close" in lowered:
            return Plan(intent="close_app", payload={"package": "com.example.app"})
        return Plan(intent="search_web", payload={"query": text})

