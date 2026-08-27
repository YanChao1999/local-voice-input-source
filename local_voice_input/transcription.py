"""Local-only Whisper transcription."""

from __future__ import annotations

import io
import tempfile
import wave
from pathlib import Path


class LocalWhisperTranscriber:
    """Transcribe with a model directory already present on the local machine."""

    def __init__(self, model_path: Path, device: str = "cpu", compute_type: str = "int8"):
        self.model_path = Path(model_path)
        if not self.model_path.is_dir():
            raise NotADirectoryError(f"local model directory does not exist: {self.model_path}")
        try:
            from faster_whisper import WhisperModel
        except ImportError as exc:
            raise RuntimeError(
                "faster-whisper is required for transcription; install project dependencies"
            ) from exc
        self._model = WhisperModel(
            str(self.model_path), device=device, compute_type=compute_type, local_files_only=True
        )

    def transcribe(self, wav_audio: bytes, language: str | None = None) -> str:
        with tempfile.NamedTemporaryFile(suffix=".wav") as audio_file:
            audio_file.write(wav_audio)
            audio_file.flush()
            segments, _ = self._model.transcribe(audio_file.name, language=language)
            return " ".join(segment.text.strip() for segment in segments).strip()


def validate_wav(audio: bytes) -> None:
    """Fail early with a useful error when a recorder returns invalid audio."""
    try:
        with wave.open(io.BytesIO(audio), "rb") as wav:
            if wav.getnframes() == 0:
                raise ValueError("recorded audio is empty")
    except (wave.Error, EOFError) as exc:
        raise ValueError("recorder did not return a valid WAV stream") from exc
