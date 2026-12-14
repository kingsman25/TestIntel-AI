# TestIntel AI

AI-assisted test failure triage for QA and SDET workflows.

## Features
- Application defects, automation issues, test data problems, environment failures and inconclusive results.
- JUnit XML, basic TestNG XML, supported pytest JSON and plain-text logs.
- Offline heuristic classification and optional OpenAI reasoning.
- Evidence, qualitative confidence, recommendations, JSON export and SQLite reviewer feedback.

## Architecture

```mermaid
flowchart TD
 A[Reports and logs] --> B[Parse and redact]
 B --> C[Rule engine]
 C --> D[Optional AI reasoning]
 D --> E[Evidence validation]
 E --> F[Streamlit dashboard]
 E --> G[FastAPI]
 E --> H[SQLite history]
```

## Local setup

Python 3.11+ recommended.

```bash
git clone https://github.com/kingsman25/TestIntel-AI.git
cd TestIntel-AI
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
python -m streamlit run app.py
```

Open http://localhost:8501 and upload sample.xml or insurance_regression_report.xml.

For optional AI, set OPENAI_API_KEY in your local shell or hosting secrets, optionally OPENAI_MODEL, and enable the AI checkbox. API usage may incur charges. Never commit credentials.

## REST API

```bash
python -m uvicorn api:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000/docs. Example:

```bash
curl -X POST http://127.0.0.1:8000/analyze -H 'Content-Type: application/json' -d '{"name":"payment","text":"NullPointerException","use_ai":false}'
```

## Deployment

For Streamlit Community Cloud, select this repository, branch main, and app.py as the entry point. Use sanitized synthetic data only. Local SQLite storage may not persist across restarts. The API is unauthenticated and must not be exposed publicly without additional security.

## Limitations

This is an MVP. Confidence is qualitative, not calibrated. Redaction is incomplete. AI evidence validation checks literal presence, not causal correctness. Reports and logs are not automatically correlated. Feedback is stored but does not train the classifier. RAG, Jira integration and automated remediation are future work.
