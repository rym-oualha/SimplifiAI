"""
Text-to-Speech utilities for SimplifiAI.

Responsible for:
- generating speech
- saving audio
- suppressing verbose Coqui logs
"""

import contextlib
import os
import sys
from pathlib import Path

from TTS.api import TTS

OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

@contextlib.contextmanager
def suppress_output():
    """
    Hide stdout/stderr produced by Coqui TTS.
    """

    with open(os.devnull, "w") as devnull:

        old_stdout = sys.stdout
        old_stderr = sys.stderr

        sys.stdout = devnull
        sys.stderr = devnull

        try:
            yield

        finally:
            sys.stdout = old_stdout
            sys.stderr = old_stderr


_tts_model = None


def get_tts_model():
    """
    Load the TTS model once and reuse it.

    Loading Coqui takes several seconds, so
    we cache the model in memory.
    """

    global _tts_model

    if _tts_model is None:

        with suppress_output():

            _tts_model = TTS(
                model_name="tts_models/en/ljspeech/tacotron2-DDC",
                progress_bar=False,
                gpu=False,
            )

    return _tts_model


def generate_audio(
    text: str,
    filename: str = "summary.wav",
) -> str:
    """
    Convert text into speech.

    Parameters
    ----------
    text : str
        Text to convert.

    filename : str
        Output filename.

    Returns
    -------
    str
        Path to generated audio.
    """

    if not text.strip():
        raise ValueError("Cannot generate audio from empty text.")

    output_path = OUTPUT_DIR / filename

    model = get_tts_model()

    with suppress_output():

        model.tts_to_file(
            text=text,
            file_path=str(output_path),
        )

    return str(output_path)