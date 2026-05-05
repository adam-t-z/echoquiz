# EchoQuiz Version 0.1

EchoQuiz is a simple CLI tool that turns audio into multiple-choice quizzes using local AI.

It:

* 🎧 extracts a time range from audio
* 🧠 transcribes speech using faster-whisper
* 🤖 generates quiz questions using Ollama
* 💾 saves quizzes as JSON

---

# ⚙️ Requirements

### 1. Install `uv`

```bash id="uv1"
curl -Ls https://astral.sh/uv/install.sh | sh 
```

---

### 2. Install system dependency

```bash id="ff1"
sudo apt install ffmpeg
```

(macOS: `brew install ffmpeg`)

---

### 3. Install Python dependencies

```bash id="uv2"
uv sync
```

---

### 4. Install Ollama

Install:
[https://ollama.com](https://ollama.com)

Run Ollama (default port: **11434**):

```bash id="ollama1"
ollama serve
```

Pull and run the model:

```bash id="ollama2"
ollama run qwen2.5-coder:7b
```

---

# ▶️ Usage

```bash id="run1"
uv run echoquiz.py --file audio.mp3 --start 0 --end 10 --q 5 # 5 questions
```

---

# 🧠 Pipeline

```text id="flow1"
audio file
   ↓
ffmpeg (time slicing)
   ↓
faster-whisper (transcription)
   ↓
Ollama (qwen2.5-coder:7b)
   ↓
MCQ generation
   ↓
JSON saved
```

---

# 📦 Output

```text id="out1"
quizzes/quiz_YYYYMMDD_HHMMSS.json
```

Example:

```json id="out2"
{
  "questions": [
    {
      "question": "...",
      "A": "...",
      "B": "...",
      "C": "...",
      "D": "...",
      "correct": "A"
    }
  ]
}
```

---

# 🧩 Why EchoQuiz?

* local-first AI
* no cloud APIs
* minimal dependencies
* CLI-first architecture (UI later)

---

# 🚀 Future upgrades

* TUI (arrow-key interface)
* Quizing layer
* quiz review system
* make it modular
* persistent storage (SQLite)
