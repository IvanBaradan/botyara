from loguru import logger

from .android_bridge import ANDROID


class VPNService:
    """Placeholder for Android VpnService integration."""

    def __init__(self) -> None:
        self._android_vpn = AndroidVPNAdapter() if ANDROID.available else None

    def connect(self) -> None:
        logger.info("VPN connect requested")
        if self._android_vpn:
            self._android_vpn.open_settings()

    def disconnect(self) -> None:
        logger.info("VPN disconnect requested")
        if self._android_vpn:
            self._android_vpn.open_settings()


class AndroidVPNAdapter:
    """First step: open VPN settings screen to let user toggle profiles."""

    def __init__(self) -> None:
        self._bridge = ANDROID
        self._intent_cls = self._bridge.autoclass("android.content.Intent")
        self._settings_cls = self._bridge.autoclass("android.provider.Settings")
        self._activity = self._bridge.activity

    def open_settings(self) -> None:
        try:
            intent = self._intent_cls(self._settings_cls.ACTION_VPN_SETTINGS)
            intent.addFlags(self._intent_cls.FLAG_ACTIVITY_NEW_TASK)
            self._activity.startActivity(intent)
        except Exception as exc:  # noqa: BLE001
            logger.error("Failed to open VPN settings: {}", exc)

