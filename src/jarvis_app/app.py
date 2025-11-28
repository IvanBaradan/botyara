from __future__ import annotations

from loguru import logger

from .core.intent_router import IntentRouter
from .services.context import AppContext
from .ui.shell import JarvisShellApp


def run_app() -> None:
    """Initialize dependency graph and launch Kivy UI."""
    context = AppContext()
    router = IntentRouter(context=context)
    logger.info("Bootstrapping Jarvis AI assistant")
    JarvisShellApp(intent_router=router).run()


