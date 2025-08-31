# gpt.py
import os
from openai import OpenAI

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("⚠️ Please set your OPENAI_API_KEY environment variable.")

client = OpenAI(api_key=api_key)

def ask_gpt(user_text):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a friendly voice assistant."},
            {"role": "user", "content": user_text}
        ]
    )
    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    while True:
        user = input("🧑 You: ")
        if user.lower() in {"quit", "exit"}:
            print("👋 Goodbye!")
            break

        reply = ask_gpt(user)
        print("🤖 Assistant:", reply)