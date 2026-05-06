import logging
from faster_whisper import WhisperModel

logger = logging.getLogger(__name__)

# =========================================================
# 🧠 STEP 2 — Transcription (faster-whisper)
# =========================================================

class Transcriber:
    """
    Loads Whisper model once and reuses it for multiple transcriptions.
    """

    def __init__(
        self,
        model_size: str = "base",
        device: str = "cpu",
        compute_type: str = "int8",
    ):
        logger.info(f"Loading Whisper model: {model_size}")

        self.model = WhisperModel(
            model_size,
            device=device,
            compute_type=compute_type,
        )

    def transcribe(self, audio_file: str) -> str:
        """
        Transcribe audio file into plain text.
        """

        logger.info(f"Starting transcription: {audio_file}")

        try:
            segments, info = self.model.transcribe(audio_file)

            transcript = " ".join(seg.text for seg in segments).strip()

            logger.info(
                f"Transcription completed | duration={info.duration:.2f}s"
            )

            return transcript

        except Exception as e:
            logger.error(f"Transcription failed: {e}")
            raise