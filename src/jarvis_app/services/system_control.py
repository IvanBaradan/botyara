from __future__ import annotations

from loguru import logger

from .applications import ApplicationsService
from .audio import AudioService
from .context import AppContext
from .network import VPNService
from .search import WebSearchService


class SystemController:
    """Abstracts platform-specific actions."""

    def __init__(self, context: AppContext) -> None:
        self._context = context
        self._audio = AudioService(context=context)
        self._apps = ApplicationsService()
        self._vpn = VPNService()
        self._search = WebSearchService()

    def set_volume(self, level: int | None) -> None:
        if level is None:
            logger.warning("Volume level missing; fallback to previous.")
            level = self._audio.snapshot()["level"]
        self._audio.set_level(level)

    def adjust_volume_relative(self, delta: int) -> None:
        logger.info("Adjusting volume by {}", delta)
        self._audio.adjust(delta)

    def mute_volume(self) -> None:
        self._audio.mute()

    def unmute_volume(self) -> None:
        self._audio.unmute()

    def toggle_vpn(self, enabled: bool) -> None:
        if enabled:
            self._vpn.connect()
        else:
            self._vpn.disconnect()

    def launch_app(self, package_name: str) -> None:
        self._apps.launch(package_name)

    def close_app(self, package_name: str) -> None:
        self._apps.close(package_name)

    def search_web(self, query: str) -> str:
        return self._search.search(query)

