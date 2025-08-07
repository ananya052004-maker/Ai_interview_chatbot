import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_questions(domain):
    prompt = (
        f"You are an expert technical interviewer. "
        f"Create 5 technical interview questions for a candidate in the '{domain}' domain. "
        f"Only output the 5 questions in a numbered list."
    )

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are an AI interviewer."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=500
    )

    result = response.choices[0].message.content.strip()
    questions = [line.split(". ", 1)[-1] for line in result.split("\n") if line.strip()]
    return questions[:5]
