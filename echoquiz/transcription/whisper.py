from faster_whisper import WhisperModel

# =========================================================
# 🧠 STEP 2 — Transcription (faster-whisper)
# =========================================================
def transcribe_audio(audio_file):
    """
    Transcribe audio using faster-whisper.
    """
    model = WhisperModel("base", device="cpu", compute_type="int8")

    segments, _ = model.transcribe(audio_file)

    transcript = " ".join([seg.text for seg in segments])
    return transcript.strip()