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