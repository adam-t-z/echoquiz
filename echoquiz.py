import os
import json
import subprocess
import requests
from datetime import datetime
from faster_whisper import WhisperModel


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


# =========================================================
# 🤖 STEP 3 — LLM (Ollama quiz generation)
# =========================================================
def generate_quiz_with_ollama(transcript, num_questions=5):
    """
    Send transcript to local Ollama model and get structured MCQs.
    """

    prompt = f"""
You are a system that outputs ONLY valid JSON. Make a list of questions to test the user on the transcribed text. The questions should be multiple-choice and cover the key ideas.

STRICT RULES:
- Output ONLY raw JSON
- No markdown
- No explanations
- No code blocks
- No extra text
- All strings must use double quotes
- Must be valid JSON parsable by Python json.loads()

Schema:
{{
  "questions": [
    {{
      "question": "string",
      "A": "string",
      "B": "string",
      "C": "string",
      "D": "string",
      "correct": "A|B|C|D"
    }}
  ]
}}

Transcript:
{transcript}
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen2.5-coder:7b",
            "prompt": prompt,
            "stream": False
        }
    )

    output = response.json()["response"]

    # Try parsing JSON safely
    try:
        quiz = json.loads(output)
    except json.JSONDecodeError:
        raise Exception("LLM did not return valid JSON:\n" + output)

    return quiz


# =========================================================
# 💾 STEP 4 — Save quiz
# =========================================================
def save_quiz(quiz, output_dir="quizzes"):
    """
    Save quiz to timestamped JSON file.
    """
    os.makedirs(output_dir, exist_ok=True)

    filename = datetime.now().strftime("quiz_%Y%m%d_%H%M%S.json")
    path = os.path.join(output_dir, filename)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(quiz, f, indent=2, ensure_ascii=False)

    return path


# =========================================================
# 🚀 FULL PIPELINE
# =========================================================
def run_pipeline(
    audio_file,
    start_min,
    end_min,
    num_questions=5
):
    print("\n🎧 Extracting audio segment...")
    segment = extract_audio_segment(audio_file, start_min, end_min)

    print("🧠 Transcribing audio...")
    transcript = transcribe_audio(segment)

    print("\n🤖 Generating quiz with Ollama...")
    quiz = generate_quiz_with_ollama(transcript, num_questions)

    print("💾 Saving quiz...")
    path = save_quiz(quiz)

    print("\n✔ DONE")
    print("Saved to:", path)

    return path


# =========================================================
# 🧪 CLI ENTRY (simple test run)
# =========================================================
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="EchoQuiz pipeline")

    parser.add_argument("--file", required=True, help="Audio file path")
    parser.add_argument("--start", type=int, required=True, help="Start time (min)")
    parser.add_argument("--end", type=int, required=True, help="End time (min)")
    parser.add_argument("--q", type=int, default=5, help="Number of questions")

    args = parser.parse_args()

    run_pipeline(
        args.file,
        args.start,
        args.end,
        args.q
    )