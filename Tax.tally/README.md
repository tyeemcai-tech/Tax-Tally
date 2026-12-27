# Template 001: Kenya Tax Assistant (light RAG)

Asks questions over Kenyan tax PDFs and answers with sources, running locally with Ollama.
It is a learning project and gives information, not professional tax advice.

## Setup

    .\setup.bat

Scanned pages also need Tesseract installed.

## Use

Put PDFs in `data\raw\`, then from this folder:

    .venv\Scripts\python -m scripts.ingest
    .venv\Scripts\python -m scripts.ask "When does section 43 come into operation?"
    .venv\Scripts\python -m scripts.ask "What is the VAT registration threshold?" --no-llm
    .venv\Scripts\python -m scripts.ask "And section 17?" --chat demo
    .venv\Scripts\python -m evals.run_eval
    .venv\Scripts\python -m pytest
    .venv\Scripts\python -m uvicorn src.api.app:app

`ingest` only processes new or changed files and drops removed ones.
Run `scripts.reindex` after changing parsing or chunking code.

## Settings

`configs\settings.yaml`, overridden by `.env` or environment variables.
`setup.bat` does not read either file; it pulls its default models unless you set the variables.

## Known limits

- Page headers are not removed.
- Effective dates and amendments are not tracked.
- No login or permissions. Keep the API on your own machine.
- `data\app.db` stores questions, answers and retrieved text. Treat it as private.
- Long-term memory of user facts is not built, only conversation history.

## Sources

- [Finance Act, 2026](https://www.kra.go.ke/images/publications/Finance-Act-2026.pdf)