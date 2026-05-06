# test_run.py

from echoquiz.audio.extractor import extract_audio_segment
from echoquiz.transcription.whisper import Transcriber
from echoquiz.quiz.ollama import generate_quiz_with_ollama
from echoquiz.storage.save import save_quiz


segment = extract_audio_segment("5amclub.mp3", 0, 1)
transcript = Transcriber().transcribe(segment)
quiz = generate_quiz_with_ollama(transcript, 5)
path = save_quiz(quiz)

print("Saved to:", path)