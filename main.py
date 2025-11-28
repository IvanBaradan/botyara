from __future__ import annotations

"""Buildozer entrypoint for Kivy Android packaging."""

from pathlib import Path
import sys

# Ensure packaged app can import the src/ package layout.
PROJECT_ROOT = Path(__file__).resolve().parent
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from jarvis_app.app import run_app  # noqa: E402


def main() -> None:
    run_app()


if __name__ == "__main__":
    main()




