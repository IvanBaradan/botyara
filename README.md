## Jarvis AI Mobile Assistant

Python-first prototype of an AI mobile companion that can:

- stay active in the background via a service layer,
- expose quick actions through a widget-like surface,
- orchestrate automation tasks (open/close apps, toggle VPN, adjust volume, perform searches),
- route user intent through a lightweight AI planner before executing system actions.

### Stack

- **Python 3.13**
- **Kivy** for the mobile UI shell (packaged for Android via Buildozer).
- **Pyjnius** stubs for accessing Android system services.
- **HTTPX / OpenAI-compatible client** for cloud LLM calls (pluggable).

### Local setup

```bash
py -3.13 -m venv .venv
.venv\Scripts\activate
pip install --upgrade pip
pip install -e .
```

Copy `env.sample` to `.env` and set your LLM credentials. По умолчанию конфиг заточен под DeepSeek (не блокируется в РФ и совместим с OpenAI API):

```bash
copy env.sample .env  # Windows
# edit .env and fill OPENAI_API_KEY (DeepSeek key), OPENAI_BASE_URL, model etc.
```

### Dev entrypoint

```bash
python -m jarvis_app
```

This launches the desktop preview (Kivy window) so you can iterate quickly before packaging for Android.

### CLI helpers

- `python -m jarvis_app.cli chat` — интерактивный чат.
- `python -m jarvis_app.cli run "включи vpn"` — выполнить одиночную команду (удобно для тестов/скриптов).
- `python -m jarvis_app.cli check-llm` — проверить `.env` и сделать тестовый вызов планера.

### Android packaging (later)

1. Install WSL/Ubuntu, Buildozer, and the Android SDK/NDK.
2. Copy this repo into the WSL environment (or use a Linux machine/CI runner).
3. Ensure prerequisites inside WSL:
   ```bash
   sudo apt update
   sudo apt install -y build-essential git python3 python3-venv openjdk-17-jdk unzip
   pipx install buildozer
   ```
4. From the project root run:
   ```bash
   buildozer android debug
   ```
   Это подтянет SDK/NDK, соберёт Kivy APK на базе `buildozer.spec` и положит готовый `bin/*.apk`.
5. Подпишите и установите APK:
   ```bash
   adb install -r bin/jarvisai-0.1.0-debug.apk
   ```

### Docker-based build (Windows-friendly)

Если нет желания настраивать WSL вручную, используйте Docker Desktop:

```powershell
# PowerShell
./scripts/build_android_docker.ps1
```

или

```bash
./scripts/build_android_docker.sh
```

Скрипт соберёт образ на основе `docker/Dockerfile.buildozer`, примонтирует текущий репозиторий в контейнер и выполнит `buildozer android debug`. Результирующий APK появится в `bin/` на хосте.

### Roadmap

1. Intent parser + AI orchestrator
2. System control adapters (volume, VPN, app switcher)
3. Background service + persistent notification
4. Widget layout and push actions
5. Privacy, safety guardrails, and on-device caching


