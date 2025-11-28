from __future__ import annotations

from pathlib import Path

from kivy.app import App
from kivy.lang import Builder
from kivy.properties import ObjectProperty, StringProperty
from kivy.uix.boxlayout import BoxLayout

from ..core.intent_router import IntentResult, IntentRouter


class JarvisPanel(BoxLayout):
    intent_router: IntentRouter = ObjectProperty(None)
    last_response = StringProperty("Добро пожаловать в Jarvis AI Companion.")

    def on_submit(self, text_input) -> None:
        text = text_input.text.strip()
        if not text:
            return
        result = self.intent_router.handle_user_input(text)
        self._render(result)
        text_input.text = ""

    def _render(self, result: IntentResult) -> None:
        status = "✅" if result.success else "⚠️"
        self.last_response = f"{status} {result.message}"


class JarvisShellApp(App):
    def __init__(self, intent_router: IntentRouter, **kwargs):
        super().__init__(**kwargs)
        self.intent_router = intent_router

    def build(self):
        kv_path = Path(__file__).with_name("jarvis.kv")
        Builder.load_file(str(kv_path))
        panel = JarvisPanel()
        panel.intent_router = self.intent_router
        return panel

