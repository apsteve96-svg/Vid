"""Shared contract for interchangeable generation engines."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class GenerationRequest:
    prompt: str
    output_dir: Path
    model_id: str
    width: int = 832
    height: int = 480
    duration_seconds: float = 5.0
    seed: int | None = None
    reference_image: Path | None = None
    options: dict[str, Any] = field(default_factory=dict)


@dataclass
class GenerationResult:
    engine_id: str
    output_path: Path
    metadata: dict[str, Any] = field(default_factory=dict)


class VideoEngine(ABC):
    engine_id: str

    @abstractmethod
    def validate(self, request: GenerationRequest) -> None:
        """Raise a clear error if the runtime cannot satisfy the request."""

    @abstractmethod
    def generate(self, request: GenerationRequest) -> GenerationResult:
        """Generate one clip and return its path and metadata."""
