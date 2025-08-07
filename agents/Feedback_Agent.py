import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_feedback_and_score(question, answer):
    prompt = f"""
You are an AI interviewer evaluating a candidate's answer to a technical interview question.

Please respond in the following format:

---
Feedback:
<1 short line of specific feedback>

Score:
<An integer between 1 and 10>
---

Here is the candidate's response:

Question: {question}
Answer: {answer}
"""

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=200
    )

    output = response.choices[0].message.content.strip()

    feedback = "Feedback not available."
    score = 1

    try:
        lines = output.splitlines()
        for i, line in enumerate(lines):
            if line.strip().lower().startswith("feedback"):
                feedback = lines[i + 1].strip() if i + 1 < len(lines) else feedback
            if line.strip().lower().startswith("score"):
                score_line = lines[i + 1].strip() if i + 1 < len(lines) else "1"
                score = int(''.join(filter(str.isdigit, score_line)))
    except Exception:
        feedback = "Could not parse feedback correctly."
        score = 1

    # ✅ Return feedback and score as a tuple
    return feedback, score
