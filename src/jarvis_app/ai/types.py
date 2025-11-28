from __future__ import annotations

from pydantic import BaseModel, Field


class Plan(BaseModel):
    intent: str = Field(..., description="Normalized intent label")
    payload: dict = Field(default_factory=dict, description="Parameters for execution")


