"""Command-line entry point for local voice input."""

import argparse
from pathlib import Path

from local_voice_input import VoiceInput, VoiceInputConfig


def main() -> None:
    parser = argparse.ArgumentParser(description="Transcribe microphone audio locally and paste it.")
    parser.add_argument("model_path", type=Path, help="path to a downloaded faster-whisper model")
    parser.add_argument("--duration", type=float, default=5.0, help="seconds to record (default: 5)")
    parser.add_argument("--sample-rate", type=int, default=16000)
    parser.add_argument("--language", help="optional language code, e.g. en")
    parser.add_argument("--device", default="cpu", choices=("cpu", "cuda"))
    parser.add_argument("--compute-type", default="int8")
    args = parser.parse_args()
    config = VoiceInputConfig(
        model_path=args.model_path,
        duration=args.duration,
        sample_rate=args.sample_rate,
        device=args.device,
        compute_type=args.compute_type,
        language=args.language,
    )
    text = VoiceInput(config).listen_once()
    if text:
        print(text)


if __name__ == "__main__":
    main()
