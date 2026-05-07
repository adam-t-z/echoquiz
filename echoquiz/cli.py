import argparse
from echoquiz.audio.extractor import extract_audio_segment
from echoquiz.transcription.whisper import Transcriber
from echoquiz.quiz.ollama import generate_quiz_with_ollama
from echoquiz.storage.save import save_quiz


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
        help="Output directory for quiz JSON (default: quizzes)",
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
    path = save_quiz(quiz, args.output)

    print(f"\nQuiz saved to: {path}")
