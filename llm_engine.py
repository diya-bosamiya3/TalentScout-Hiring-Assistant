from openai import OpenAI
from config import GROQ_API_KEY, BASE_URL, MODEL_NAME
from prompts import build_question_prompt

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url=BASE_URL
)

def generate_questions(tech_stack):
    prompt = build_question_prompt(tech_stack)

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "You are a technical interviewer."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content