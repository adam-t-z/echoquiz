import subprocess
from pathlib import Path
import logging

# =========================================================
# 🔧 Logging setup
# =========================================================
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(name)s | %(levelname)s | %(message)s"
)
logger = logging.getLogger(__name__)


# =========================================================
# 🎧 STEP 1 — Extract audio segment using ffmpeg
# =========================================================
def extract_audio_segment(
    input_file: str,
    start_min: float,
    end_min: float,
    output_file: str = "segment.wav",
    sample_rate: int = 16000,
    channels: int = 1,
) -> str:
    """
    Extract a portion of audio using ffmpeg.
    """

    logger.info(f"Starting extraction: {start_min}min → {end_min}min")

    if start_min < 0 or end_min <= start_min:
        logger.error("Invalid time range provided")
        raise ValueError("Invalid time range: ensure 0 <= start < end")

    if not Path(input_file).exists():
        logger.error(f"Input file not found: {input_file}")
        raise FileNotFoundError(f"Input file not found: {input_file}")

    start_sec = start_min * 60
    duration = (end_min - start_min) * 60

    cmd = [
        "ffmpeg",
        "-y",
        "-ss", str(start_sec),
        "-i", input_file,
        "-t", str(duration),
        "-ac", str(channels),
        "-ar", str(sample_rate),
        output_file,
    ]

    logger.info(f"Running ffmpeg command: {' '.join(cmd)}")

    try:
        subprocess.run(
            cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            check=True
        )
        logger.info(f"Extraction completed: {output_file}")
    except subprocess.CalledProcessError as e:
        logger.error("ffmpeg failed during extraction")
        logger.error(e.stderr.decode("utf-8", errors="ignore"))
        raise

    return output_file