"""Application orchestration for one-shot local voice input."""

from __future__ import annotations

from .audio import AudioRecorder, MicrophoneRecorder
from .config import VoiceInputConfig
from .output import KeyboardOutput
from .transcription import LocalWhisperTranscriber, validate_wav


class VoiceInput:
    def __init__(
        self,
        config: VoiceInputConfig,
        recorder: AudioRecorder | None = None,
        transcriber=None,
        output=None,
    ):
        self.config = config
        self.recorder = recorder or MicrophoneRecorder()
        self.transcriber = transcriber or LocalWhisperTranscriber(
            config.model_path, config.device, config.compute_type
        )
        self.output = output or KeyboardOutput()

    def listen_once(self) -> str:
        audio = self.recorder.record(
            self.config.duration, self.config.sample_rate, self.config.channels
        )
        validate_wav(audio)
        text = self.transcriber.transcribe(audio, self.config.language)
        self.output.send(text)
        return text
