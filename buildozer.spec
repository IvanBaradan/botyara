[app]
title = Jarvis AI Companion
package.name = jarvisai
package.domain = org.jarvis
source.dir = .
source.include_exts = py,kv,txt,md,env
version = 0.1.0
requirements = python3,kivy,httpx,pydantic,python-dotenv,typer,rich,loguru,openai,pyjnius
orientation = portrait
fullscreen = 0
android.api = 31
android.minapi = 27
android.sdk = 31
android.ndk = 25c
android.archs = armeabi-v7a, arm64-v8a
android.permissions = INTERNET,ACCESS_NETWORK_STATE,MODIFY_AUDIO_SETTINGS,KILL_BACKGROUND_PROCESSES,POST_NOTIFICATIONS,REQUEST_IGNORE_BATTERY_OPTIMIZATIONS
android.allow_backup = True
android.log_level = 2
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1




