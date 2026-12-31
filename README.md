# Projects 01–02: Local LLM Integration and FastAPI AI Application

This repository preserves two learning milestones in one codebase: first calling a local Ollama model from Python, then exposing that same integration through a FastAPI REST API. The shared folder and source are kept together because the API and direct smoke script both use `app.ai_service`.

## Project objective
Learn how to connect Python to a local large language model and make that capability available through a small HTTP application.

## Business problem
Applications need a stable interface for submitting questions to an AI model without requiring every client to speak directly to the model server.

## Concepts learned
Local model serving, HTTP requests, Ollama's chat API, FastAPI routes, Pydantic request validation, health checks, error handling, and reuse of a service module across direct and API-based calls.

## Architecture

```text
Milestone 01: Python smoke script -> app.ai_service -> local Ollama /api/chat
Milestone 02: Client -> FastAPI /chat -> app.ai_service -> local Ollama /api/chat
```

`app/ai_service.py` owns the Ollama request. `app/main.py` validates API input and calls that service. The root `test_ai.py` demonstrates the direct Python call.

## Technologies
Python, FastAPI, Pydantic, Requests, Uvicorn, Ollama, and the configured Qwen 2.5 0.5B model.

## Implementation
The first milestone is represented by the shared Ollama client and the root-level direct smoke script. The second milestone adds the FastAPI application, root health route, and `POST /chat`. Both use the same AI service function.

## Installation
Install Python 3.10 or later and Ollama. From this folder, create and activate a virtual environment, then install the Python dependencies:

```powershell
python -m pip install -r requirements.txt
```

Start Ollama and make the model configured in `app/ai_service.py` available locally. The Ollama endpoint and model name are currently fixed in source.

## Execution
Run the API from this directory:

```powershell
python -m uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs`. The health route is `GET /`; send a JSON body such as `{"question":"Explain AI agents"}` to `POST /chat`.

To use the direct Python smoke script instead, run:

```powershell
python test_ai.py
```

It makes a live request to Ollama and prints the generated answer.

## Testing and validation
The root `test_ai.py` is a manual live-service smoke script, not an isolated automated test suite. It requires Ollama and the configured model to be available. No test results are claimed here.

## Simulation versus real integration
When configured and running, Ollama performs local model inference. The application does not connect to Oracle Fusion; Oracle Fusion appears only in an example prompt.

## Known limitations
The Ollama endpoint and model are hard-coded, calls are synchronous, and the API has no authentication or persistence. There is no automated unit test suite, dependency versions are not pinned, and the smoke script depends on a live model service.

## Future enhancements
Move model settings to environment variables, add mocked unit tests for service and API behavior, add request tracing and authentication, and document deployment options while keeping local model integration optional.

## Learning documents

The selected Project 01 and Project 02 guides are in [`docs/learning/`](docs/learning/README.md). The expanded Project 02 guide contains historical local-environment screenshots; review them before making the repository public.
