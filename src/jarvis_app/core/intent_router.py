from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Dict

from loguru import logger

from ..ai.orchestrator import AIOrchestrator
from ..services.context import AppContext
from ..services.system_control import SystemController


@dataclass
class IntentResult:
    success: bool
    message: str


class IntentRouter:
    """Maps high-level AI output to concrete service calls."""

    def __init__(self, context: AppContext) -> None:
        self._context = context
        self._orchestrator = AIOrchestrator(context=context)
        self._controller = SystemController(context=context)
        self._actions: Dict[str, Callable[[dict], IntentResult]] = {
            "adjust_volume": self._handle_volume,
            "adjust_volume_relative": self._handle_volume_relative,
            "mute_volume": self._handle_mute,
            "unmute_volume": self._handle_unmute,
            "toggle_vpn": self._handle_vpn,
            "launch_app": self._handle_launch_app,
            "close_app": self._handle_close_app,
            "search_web": self._handle_search,
        }

    def handle_user_input(self, text: str) -> IntentResult:
        logger.debug("Routing user input: {}", text)
        plan = self._orchestrator.plan(text)
        handler = self._actions.get(plan.intent)
        if handler:
            return handler(plan.payload)
        return IntentResult(False, f"Unknown intent: {plan.intent}")

    def _handle_volume(self, payload: dict) -> IntentResult:
        level = payload.get("level")
        self._controller.set_volume(level)
        return IntentResult(True, f"Volume set to {level}")

    def _handle_volume_relative(self, payload: dict) -> IntentResult:
        delta = payload.get("delta", 1)
        self._controller.adjust_volume_relative(delta)
        return IntentResult(True, f"Volume adjusted by {delta}")

    def _handle_mute(self, payload: dict) -> IntentResult:  # noqa: ARG002 - payload unused
        self._controller.mute_volume()
        return IntentResult(True, "Volume muted")

    def _handle_unmute(self, payload: dict) -> IntentResult:  # noqa: ARG002
        self._controller.unmute_volume()
        return IntentResult(True, "Volume unmuted")

    def _handle_vpn(self, payload: dict) -> IntentResult:
        enabled = payload.get("enabled", True)
        self._controller.toggle_vpn(enabled)
        state = "enabled" if enabled else "disabled"
        return IntentResult(True, f"VPN {state}")

    def _handle_launch_app(self, payload: dict) -> IntentResult:
        package = payload.get("package")
        display = payload.get("display_name", package)
        self._controller.launch_app(package)
        return IntentResult(True, f"Launched {display}")

    def _handle_close_app(self, payload: dict) -> IntentResult:
        package = payload.get("package")
        display = payload.get("display_name", package)
        self._controller.close_app(package)
        return IntentResult(True, f"Closed {display}")

    def _handle_search(self, payload: dict) -> IntentResult:
        query = payload.get("query")
        result = self._controller.search_web(query)
        return IntentResult(True, result)

