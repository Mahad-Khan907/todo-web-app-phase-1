"""Data models for the CLI Todo Application."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """Represents a single todo task."""
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False