import argparse
import os
from datetime import datetime

from echoquiz.audio.extractor import extract_audio_segment
from echoquiz.transcription.whisper import Transcriber
from echoquiz.quiz.ollama import generate_quiz_with_ollama
from echoquiz.storage.save import save_quiz
from echoquiz.utils.convert import json_to_anki_txt


def main():
    parser = argparse.ArgumentParser(
        description="Turn audio files into multiple-choice quizzes using local AI"
    )
    parser.add_argument(
        "--file",
        "-f",
        required=True,
        help="Input audio file (mp3, wav, etc.)",
    )
    parser.add_argument(
        "--start",
        "-s",
        type=float,
        default=0,
        help="Start time in minutes (default: 0)",
    )
    parser.add_argument(
        "--end",
        "-e",
        type=float,
        required=True,
        help="End time in minutes",
    )
    parser.add_argument(
        "--q",
        type=int,
        default=5,
        help="Number of quiz questions to generate (default: 5)",
    )
    parser.add_argument(
        "--output",
        "-o",
        default="quizzes",
        help="Output directory (default: quizzes)",
    )
    parser.add_argument(
        "--format",
        "-fmt",
        choices=["txt", "json"],
        default="txt",
        help="Output format: txt (Anki-importable) or json (default: txt)",
    )
    parser.add_argument(
        "--whisper-model",
        default="base",
        help="Whisper model size: tiny/base/small/medium/large (default: base)",
    )
    parser.add_argument(
        "--ollama-model",
        default="qwen2.5-coder:7b",
        help="Ollama model name (default: qwen2.5-coder:7b)",
    )
    parser.add_argument(
        "--version",
        action="version",
        version="echoquiz 0.1.0",
    )

    args = parser.parse_args()

    segment = extract_audio_segment(args.file, args.start, args.end)
    transcript = Transcriber(model_size=args.whisper_model).transcribe(segment)
    quiz = generate_quiz_with_ollama(transcript, args.q, ollama_model=args.ollama_model)

    os.makedirs(args.output, exist_ok=True)
    stem = datetime.now().strftime("quiz_%Y%m%d_%H%M%S")

    if args.format == "json":
        path = save_quiz(quiz, args.output)
    else:
        save_quiz(quiz, args.output)
        txt_path = os.path.join(args.output, f"ankiCards/{stem}.txt")
        json_to_anki_txt(quiz, txt_path)
        path = txt_path

    print(f"\nQuiz saved to: {path}")
