import io
import unittest
import wave
from pathlib import Path

from local_voice_input.app import VoiceInput
from local_voice_input.config import VoiceInputConfig
from local_voice_input.transcription import validate_wav


def wav_bytes() -> bytes:
    output = io.BytesIO()
    with wave.open(output, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(16_000)
        wav.writeframes(b"\0\0" * 16)
    return output.getvalue()


class VoiceInputTests(unittest.TestCase):
    def test_listen_once_transcribes_and_sends_to_keyboard(self):
        model = Path(self._tmpdir.name) / "model"
        model.mkdir()
        recorder = type("Recorder", (), {"record": lambda *_: wav_bytes()})()
        transcriber = type("Transcriber", (), {"transcribe": lambda *_: "hello world"})()
        sent = []
        output = type("Output", (), {"send": lambda _, text: sent.append(text)})()

        text = VoiceInput(VoiceInputConfig(model), recorder, transcriber, output).listen_once()

        self.assertEqual(text, "hello world")
        self.assertEqual(sent, ["hello world"])

    def test_config_rejects_missing_local_model(self):
        with self.assertRaises(FileNotFoundError):
            VoiceInputConfig(Path(self._tmpdir.name) / "missing")

    def test_validate_wav_rejects_empty_audio(self):
        with self.assertRaisesRegex(ValueError, "valid WAV"):
            validate_wav(b"not wav")

    def setUp(self):
        import tempfile

        self._tmpdir = tempfile.TemporaryDirectory()

    def tearDown(self):
        self._tmpdir.cleanup()
