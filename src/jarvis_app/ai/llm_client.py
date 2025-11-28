from __future__ import annotations

import json
from typing import Optional

from loguru import logger
from openai import OpenAI

from ..services.context import AppContext
from .types import Plan


class LLMUnavailableError(RuntimeError):
    """Raised when the LLM cannot be reached or is misconfigured."""


class LLMClient:
    """Adapter around OpenAI Responses API tailored for plan extraction."""

    def __init__(self, context: AppContext) -> None:
        self._context = context
        self._client: Optional[OpenAI] = None
        if context.llm.api_key:
            kwargs = {"api_key": context.llm.api_key}
            if context.llm.base_url:
                kwargs["base_url"] = context.llm.base_url
            self._client = OpenAI(**kwargs)
        else:
            logger.warning("OPENAI_API_KEY not provided; LLM-based planning disabled.")

    @property
    def enabled(self) -> bool:
        return self._client is not None

    def generate_plan(self, user_text: str) -> Plan:
        if not self._client:
            raise LLMUnavailableError("LLM client not configured")

        logger.debug("Requesting LLM plan for '{}'", user_text)
        response = self._client.chat.completions.create(
            model=self._context.llm.model,
            temperature=self._context.llm.temperature,
            response_format={"type": "json_object"},
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Ты системный планировщик ассистента на Android. "
                        "Возвращай JSON с полями intent и payload. "
                        "Поддерживаемые intent: adjust_volume, adjust_volume_relative, "
                        "mute_volume, unmute_volume, toggle_vpn, launch_app, close_app, search_web. "
                        "Payload должен быть словарем с параметрами."
                    ),
                },
                {"role": "user", "content": user_text},
            ],
        )
        content = response.choices[0].message.content
        data = json.loads(content)
        return Plan(**data)

