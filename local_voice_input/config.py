"""Configuration for the local voice input source."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class VoiceInputConfig:
    """Runtime settings.  ``model_path`` must point to a local Whisper model."""

    model_path: Path
    duration: float = 5.0
    sample_rate: int = 16_000
    channels: int = 1
    device: str = "cpu"
    compute_type: str = "int8"
    language: str | None = None

    def __post_init__(self) -> None:
        if self.duration <= 0:
            raise ValueError("duration must be greater than zero")
        if self.sample_rate <= 0 or self.channels <= 0:
            raise ValueError("sample_rate and channels must be greater than zero")
        if not self.model_path.exists():
            raise FileNotFoundError(f"local model does not exist: {self.model_path}")
