import os

import requests
from dotenv import load_dotenv

load_dotenv()

URI = "https://api.groq.com/openai/v1/chat/completions"
API_KEY = os.getenv("GROQ_API_KEY")
MODELO = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")


def preguntar(prompt: str) -> str:
    data = {
        "messages": [
            {
                "role": "system",
                "content": "Eres un profesor profesional en la materia de probabilidad y estadística",
            },
            {"role": "user", "content": prompt},
        ],
        "model": MODELO,
        "temperature": 0.7,
        "max_tokens": 1024,
    }
    response = requests.post(URI, json=data, headers={"Authorization": f"Bearer {API_KEY}"}, timeout=30)
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]


if __name__ == "__main__":
    if not API_KEY:
        raise SystemExit("Falta GROQ_API_KEY. Copia .env.example como .env y escribe tu clave.")
    print(preguntar(input("PROMPT: ")))
