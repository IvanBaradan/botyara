from __future__ import annotations

from loguru import logger

from .android_bridge import ANDROID
from .context import AppContext


class AudioService:
    """Encapsulates audio adjustments; ready for pyjnius wiring on Android."""

    def __init__(self, context: AppContext) -> None:
        self._context = context
        lo, hi = self._context.settings["volume_range"]
        midpoint = (lo + hi) // 2
        state = self._context.settings.setdefault(
            "audio_state",
            {"level": midpoint, "muted": False},
        )
        self._level = state["level"]
        self._muted = state["muted"]
        self._android_audio = AndroidAudioAdapter() if ANDROID.available else None

    def set_level(self, level: int) -> int:
        lo, hi = self._context.settings["volume_range"]
        clamped = max(lo, min(hi, level))
        self._level = clamped
        self._save()
        logger.info("Volume level set to {}", clamped)
        if self._android_audio:
            self._android_audio.set_level(clamped)
        return clamped

    def adjust(self, delta: int) -> int:
        return self.set_level(self._level + delta)

    def mute(self) -> None:
        if self._muted:
            logger.debug("Volume already muted.")
            return
        self._muted = True
        self._save()
        logger.info("Volume muted")
        if self._android_audio:
            self._android_audio.mute()

    def unmute(self) -> None:
        if not self._muted:
            logger.debug("Volume already unmuted.")
            return
        self._muted = False
        self._save()
        logger.info("Volume unmuted")
        if self._android_audio:
            self._android_audio.unmute()

    def snapshot(self) -> dict:
        return {"level": self._level, "muted": self._muted}

    def _save(self) -> None:
        self._context.settings["audio_state"] = self.snapshot()


class AndroidAudioAdapter:
    """Best-effort bridge to Android AudioManager via pyjnius."""

    def __init__(self) -> None:
        self._bridge = ANDROID
        self._context_cls = self._bridge.autoclass("android.content.Context")
        self._audio_manager_cls = self._bridge.autoclass("android.media.AudioManager")
        service = self._bridge.system_service(
            self._context_cls.AUDIO_SERVICE, "android.media.AudioManager"
        )
        self._audio_manager = service
        if not self._audio_manager:
            logger.warning("AudioManager system service unavailable.")

    def set_level(self, level: int) -> None:
        if not self._audio_manager:
            return
        try:
            self._audio_manager.setStreamVolume(
                self._audio_manager_cls.STREAM_MUSIC,
                level,
                0,
            )
        except Exception as exc:  # noqa: BLE001
            logger.error("Failed to set Android stream volume: {}", exc)

    def mute(self) -> None:
        self._adjust(self._audio_manager_cls.ADJUST_MUTE)

    def unmute(self) -> None:
        self._adjust(self._audio_manager_cls.ADJUST_UNMUTE)

    def _adjust(self, direction: int) -> None:
        if not self._audio_manager:
            return
        try:
            self._audio_manager.adjustStreamVolume(
                self._audio_manager_cls.STREAM_MUSIC,
                direction,
                0,
            )
        except Exception as exc:  # noqa: BLE001
            logger.error("Failed to adjust Android volume: {}", exc)


