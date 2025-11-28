from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional

from loguru import logger


try:  # pragma: no cover - only available on Android runtime
    from jnius import autoclass as _autoclass  # type: ignore
    from jnius import cast as _cast  # type: ignore
    from android import mActivity as _activity  # type: ignore
except ImportError:  # Desktop fallback
    _autoclass = None
    _cast = None
    _activity = None


@dataclass
class AndroidBridge:
    """Thin helper around pyjnius to access Android services."""

    activity: Any | None
    _autoclass: Any | None
    _cast: Any | None

    def __init__(self) -> None:
        self.activity = _activity
        self._autoclass = _autoclass
        self._cast = _cast
        if not self.available:
            logger.debug("Android bridge unavailable (pyjnius/android imports failed).")

    @property
    def available(self) -> bool:
        return bool(self.activity and self._autoclass and self._cast)

    def autoclass(self, name: str) -> Any:
        if not self.available:
            raise RuntimeError("Android bridge not available")
        return self._autoclass(name)

    def cast(self, signature: str, instance: Any) -> Any:
        if not self.available:
            raise RuntimeError("Android bridge not available")
        return self._cast(signature, instance)

    def system_service(self, const_value: Any, signature: str) -> Optional[Any]:
        if not self.available:
            return None
        service = self.activity.getSystemService(const_value)
        if not service:
            return None
        return self.cast(signature, service)


ANDROID = AndroidBridge()




