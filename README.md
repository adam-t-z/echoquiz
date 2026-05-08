# EchoQuiz Version 0.1

EchoQuiz is a simple CLI tool that turns audio into multiple-choice quizzes using local AI.
---

```mermaid
flowchart LR
    A["🎧 Audio Input"] --> B["✂️ Time Range Selection"]
    B --> C["🧠 Speech-to-Text<br/>(faster-whisper)"]
    C --> D["🤖 LLM Processing<br/>(Ollama)"]
    D --> E["❓ Quiz Generation<br/>(MCQs)"]
    E --> F["💾 JSON Output"]

    subgraph LOCAL["🖥️ FULLY LOCAL "]
        B
        C
        D
        E
        F
    end

    style A fill:#0f172a,color:#fff,stroke:#38bdf8,stroke-width:2px
    style F fill:#064e3b,color:#fff,stroke:#10b981,stroke-width:2px
    style LOCAL fill:#111827,stroke:#334155,color:#cbd5e1
```


---

# ⚙️ Requirements

### 1. Install `uv`

```bash id="uv1"
curl -Ls https://astral.sh/uv/install.sh | sh 
```
or using pip
```bash
pip install uv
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

> **Important:** Need GPU to run models locally***

Run Ollama (default port: **11434**):

```bash id="ollama1"
ollama serve
```

Pull and run the model:

```bash id="ollama2"
ollama run qwen2.5-coder:7b
```

---

# 🖥️ CLI

```
uv run echoquiz --file <path> --start <min> --end <min> [options]
```

| Flag | Description |
|------|-------------|
| `--file`, `-f` | Input audio file (required) |
| `--end`, `-e` | End time in minutes (required) |
| `--start`, `-s` | Start time in minutes (default: 0) |
| `--q` | Number of quiz questions (default: 5) |
| `--output`, `-o` | Output directory (default: quizzes) |
| `--whisper-model` | Whisper model size (default: base) |
| `--ollama-model` | Ollama model name (default: qwen2.5-coder:7b) |
| `--version` | Show version |

---

# ▶️ Usage

```bash id="run1"
uv run echoquiz --file audio.mp3 --start 0 --end 10 --q 5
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
* Unit testing
* Cloud LLM Providers instead of only ollama
