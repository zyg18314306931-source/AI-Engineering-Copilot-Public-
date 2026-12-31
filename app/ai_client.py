"""Thin wrapper around the OpenAI Responses API."""

import os
from typing import Any

from openai import OpenAI


def _optional_int(value: Any) -> int | None:
    return value if isinstance(value, int) else None


def generate_answer(message: str, system_prompt: str | None = None) -> dict[str, Any]:
    """Generate an answer and return normalized text and usage metadata."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not configured")

    model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    client = OpenAI(api_key=api_key)
    instructions = system_prompt or (
        "You are an engineering-oriented AI assistant. Be accurate, explain assumptions, "
        "and distinguish verified facts from suggestions."
    )
    response = client.responses.create(
        model=model,
        instructions=instructions,
        input=message,
    )

    usage = getattr(response, "usage", None)
    usage_data = None
    if usage is not None:
        usage_data = {
            "input_tokens": _optional_int(getattr(usage, "input_tokens", None)),
            "output_tokens": _optional_int(getattr(usage, "output_tokens", None)),
            "total_tokens": _optional_int(getattr(usage, "total_tokens", None)),
        }

    return {
        "answer": response.output_text,
        "model": model,
        "usage": usage_data,
    }
