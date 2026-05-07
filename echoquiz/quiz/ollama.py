import requests
import json


# =========================================================
# 🤖 STEP 3 — LLM (Ollama quiz generation)
# =========================================================
def generate_quiz_with_ollama(
    transcript, num_questions=5, ollama_model="qwen2.5-coder:7b"
):
    """
    Send transcript to local Ollama model and get structured MCQs.
    """

    prompt = f"""
You are a system that outputs ONLY valid JSON. Make a list of {num_questions} questions to test the user on the transcribed text. The questions should be multiple-choice and cover the key ideas.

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
        json={"model": ollama_model, "prompt": prompt, "stream": False},
    )

    output = response.json()["response"].strip()

    # Strip markdown code blocks if present
    if output.startswith("```"):
        output = output.split("\n", 1)[-1]
        output = output.rsplit("```", 1)[0]
        output = output.strip()

    # Try parsing JSON safely
    try:
        quiz = json.loads(output)
    except json.JSONDecodeError:
        raise Exception("LLM did not return valid JSON:\n" + output)

    return quiz
