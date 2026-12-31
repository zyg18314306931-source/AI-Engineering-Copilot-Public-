# AI Engineering Copilot

An open-source starter project for building an engineering-oriented AI assistant with the OpenAI API.

> This is an independent community project. It is not an official OpenAI product and is not affiliated with or endorsed by OpenAI.

## What is included

- FastAPI service with a health endpoint and a chat endpoint.
- OpenAI Responses API integration using the official Python SDK.
- Environment-based configuration; API keys are never stored in source code.
- Basic request validation and structured response models.
- Lightweight usage reporting from API response metadata when available.
- Automated tests for the health endpoint that do not require an API key.

This first version is intentionally a small, runnable foundation. It does **not** claim to include a production RAG pipeline, autonomous agents, or domain-specific engineering integrations yet.

## Architecture

```text
Client
  |
  v
FastAPI (/health, /v1/chat)
  |
  v
Request validation (Pydantic)
  |
  v
OpenAI Responses API
  |
  v
Normalized answer + usage metadata
```

See [docs/architecture.md](docs/architecture.md).

## Requirements

- Python 3.10+
- An OpenAI API key for live chat requests

## Quick start

1. Clone this repository:

   ```bash
   git clone https://github.com/zyg18314306931-source/AI-Engineering-Copilot-Public-.git
   cd AI-Engineering-Copilot-Public-
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   # macOS / Linux
   source .venv/bin/activate
   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create your local environment file:

   ```bash
   cp .env.example .env
   ```

   Set `OPENAI_API_KEY` in `.env`. Never commit this file or share your key.

5. Start the API:

   ```bash
   uvicorn app.main:app --reload
   ```

6. Open the interactive API docs at http://127.0.0.1:8000/docs.

## API examples

Health check:

```bash
curl http://127.0.0.1:8000/health
```

Chat:

```bash
curl -X POST http://127.0.0.1:8000/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Explain how a surrogate model can accelerate engineering simulation.",
    "system_prompt": "You are a concise engineering assistant."
  }'
```

Example response shape:

```json
{
  "answer": "A surrogate model approximates ...",
  "model": "gpt-4.1-mini",
  "usage": {
    "input_tokens": 42,
    "output_tokens": 96,
    "total_tokens": 138
  }
}
```

Actual token counts and model output depend on the API response and selected model. The example above is illustrative.

## Configuration

| Variable | Description | Default |
|---|---|---|
| `OPENAI_API_KEY` | OpenAI API key | Required for chat |
| `OPENAI_MODEL` | Model name used by the API | `gpt-4.1-mini` |
| `APP_HOST` | Bind address | `127.0.0.1` |
| `APP_PORT` | Port | `8000` |

## Run tests

```bash
pytest
```

## Security notes

- Keep API keys in environment variables or a secret manager.
- Do not commit `.env`, credentials, private datasets, or confidential company documents.
- Apply authentication, rate limiting, logging controls, and network restrictions before exposing this service publicly.
- Review data handling and retention requirements before sending sensitive engineering information to any external API.

## Roadmap

- Add retrieval-augmented generation (RAG) over user-provided engineering documents.
- Add pluggable tools for data analysis and simulation workflows.
- Add conversation persistence and configurable observability.
- Add evaluation datasets and regression tests for engineering use cases.

Roadmap items are plans, not implemented features in this initial release.

## License

MIT. See [LICENSE](LICENSE).
