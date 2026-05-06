import subprocess

# =========================================================
# 🎧 STEP 1 — Extract audio segment using ffmpeg
# =========================================================
def extract_audio_segment(input_file, start_min, end_min, output_file="segment.wav"):
    """
    Extract a portion of audio using ffmpeg.
    """
    start_sec = start_min * 60
    duration = (end_min - start_min) * 60

    cmd = [
        "ffmpeg",
        "-y",
        "-i", input_file,
        "-ss", str(start_sec),
        "-t", str(duration),
        "-ac", "1",
        "-ar", "16000",
        output_file
    ]

    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return output_file