from app.ai_service import ask_ai

question = "Explain AI agents using an Oracle Fusion example"

answer = ask_ai(question)

print("\nAI RESPONSE:")
print(answer)