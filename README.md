# local-voice-input-source

An offline microphone input source that transcribes speech with a local
`faster-whisper` model and pastes the resulting sentence into the focused
application like keyboard input. No recording or transcription request is sent
to a remote service.

## Setup

Install the Python dependencies and place a faster-whisper model directory on
the machine (model acquisition is intentionally outside the application):

```bash
python -m pip install -r requirements.txt
```

The model directory must contain the downloaded model files and is required at
runtime; this prevents accidental network access.

## Use

Focus a text field, then run:

```bash
python main.py /path/to/model --duration 5 --language en
```

The microphone is recorded for the requested duration, transcribed locally,
and the sentence is pasted into the focused field. Use `--device cuda` and a
compatible `--compute-type` when a CUDA installation is available.

The recorder, transcriber, and keyboard output are separate interfaces, so
applications can replace them for push-to-talk controls or platform-specific
keyboard integration.