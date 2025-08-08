import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def get_advice_from_llm(summary):
    prompt = f"You are a financial advisor. Given this data: {summary}, suggest personalized financial improvements."
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return response['choices'][0]['message']['content']
