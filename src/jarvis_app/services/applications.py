from __future__ import annotations

from loguru import logger

from .android_bridge import ANDROID


class ApplicationsService:
    """Handles app launch/close operations."""

    def __init__(self) -> None:
        self._android_apps = AndroidApplicationsAdapter() if ANDROID.available else None

    def launch(self, package_name: str, display_name: str | None = None) -> None:
        name = display_name or package_name
        logger.info("Launching {}", name)
        if self._android_apps:
            self._android_apps.launch(package_name)

    def close(self, package_name: str, display_name: str | None = None) -> None:
        name = display_name or package_name
        logger.info("Closing {}", name)
        if self._android_apps:
            self._android_apps.close(package_name)


class AndroidApplicationsAdapter:
    """Launch/close apps via Android package manager."""

    def __init__(self) -> None:
        self._bridge = ANDROID
        self._intent_cls = self._bridge.autoclass("android.content.Intent")
        self._context_cls = self._bridge.autoclass("android.content.Context")
        self._activity_manager_cls = self._bridge.autoclass("android.app.ActivityManager")
        self._activity = self._bridge.activity

    def launch(self, package_name: str) -> None:
        try:
            pm = self._activity.getPackageManager()
            intent = pm.getLaunchIntentForPackage(package_name)
            if intent is None:
                logger.warning("Package '{}' not found.", package_name)
                return
            intent.addFlags(self._intent_cls.FLAG_ACTIVITY_NEW_TASK)
            self._activity.startActivity(intent)
        except Exception as exc:  # noqa: BLE001
            logger.error("Failed to launch '{}': {}", package_name, exc)

    def close(self, package_name: str) -> None:
        try:
            service = self._bridge.system_service(
                self._context_cls.ACTIVITY_SERVICE,
                "android.app.ActivityManager",
            )
            if service is None:
                logger.warning("ActivityManager not available; cannot close apps.")
                return
            service.killBackgroundProcesses(package_name)
        except Exception as exc:  # noqa: BLE001
            logger.error("Failed to close '{}': {}", package_name, exc)
