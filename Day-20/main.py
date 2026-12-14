import os

from dotenv import load_dotenv
from groq import Groq

from agent import ask

load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    raise SystemExit("GROQ_API_KEY is missing. Add it to the .env file.")

client = Groq(timeout=30)
model = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

print("Ask me something (type exit to quit).")
while True:
    try:
        question = input("\nYou: ").strip()
    except (KeyboardInterrupt, EOFError):
        break
    if question.lower() == "exit":
        break
    if not question:
        continue
    try:
        print("Assistant:", ask(client, model, question))
    except Exception as error:
        print(f"Could not get an answer ({type(error).__name__}): {str(error)[:200]}")
