import requests

# Ollama local REST API
OLLAMA_URL = "http://localhost:11434/api/chat"

# Local LLM
MODEL_NAME = "qwen2.5:0.5b"


def ask_ai(question: str) -> str:

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ],
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    return result["message"]["content"]