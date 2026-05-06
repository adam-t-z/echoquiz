from datetime import datetime
import json
import os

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
