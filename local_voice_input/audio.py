"""Microphone capture with a small, mockable interface."""

from __future__ import annotations

import io
import wave
from typing import Protocol


class AudioRecorder(Protocol):
    def record(self, duration: float, sample_rate: int, channels: int) -> bytes:
        """Return recorded audio as a PCM WAV byte stream."""


class MicrophoneRecorder:
    """Capture audio using the local sound device; no audio leaves the machine."""

    def record(self, duration: float, sample_rate: int, channels: int) -> bytes:
        try:
            import sounddevice as sd
        except ImportError as exc:
            raise RuntimeError(
                "sounddevice is required for microphone capture; install project dependencies"
            ) from exc

        frames = int(duration * sample_rate)
        recording = sd.rec(frames, samplerate=sample_rate, channels=channels, dtype="int16")
        sd.wait()
        with io.BytesIO() as output:
            with wave.open(output, "wb") as wav:
                wav.setnchannels(channels)
                wav.setsampwidth(2)
                wav.setframerate(sample_rate)
                wav.writeframes(recording.tobytes())
            return output.getvalue()
