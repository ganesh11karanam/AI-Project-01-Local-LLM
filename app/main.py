from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import requests

from app.ai_service import ask_ai


# Initialize FastAPI application

app = FastAPI(
    title="Enterprise AI Assistant",
    description="AI application powered by Ollama and Qwen LLM",
    version="1.0.0"
)


# Request model

class ChatRequest(BaseModel):

    question: str = Field(
        min_length=1,
        description="Question to be submitted to the AI model"
    )


# Health check API

@app.get("/")
def home():

    return {
        "status": "running",
        "application": "Enterprise AI Assistant",
        "version": "1.0.0"
    }


# AI Chat API

@app.post("/chat")
def chat(request: ChatRequest):

    try:

        answer = ask_ai(request.question)

        return {
            "question": request.question,
            "answer": answer
        }

    except requests.RequestException as error:

        raise HTTPException(
            status_code=503,
            detail=f"AI service unavailable: {str(error)}"
        )