"""
Structured output for SimplifiAI pipeline.
This ensures all layers (UI, CLI, API) consume the same format.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class ResearchResult:
    query: str

    search: str
    verification: str
    analysis: str
    summary: str

    audio_path: Optional[str] = None