Student AI Guide — Minimal Google ADK Agent

Overview

This folder contains a minimal scaffold for a Google ADK agent (ADK quickstart).
It defines a `root_agent` per ADK conventions and is safe to import even when
`google-adk` is not installed.

Structure

- `src/student_ai_guide/agent.py`: Minimal ADK agent scaffold (`root_agent`)
- `requirements.txt`: Lists `google-adk` and `python-dotenv`

Quick run (from project root):

```bash
PYTHONPATH=src python -c "from student_ai_guide.agent import info; print(info())"
```

Next steps

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Set your API key (Gemini / Google AI Studio) in an `.env` or environment variable:

```bash
echo 'GOOGLE_API_KEY="YOUR_API_KEY"' > .env
```

3. Run the agent using the ADK CLI (recommended):

```bash
adk run <agent-folder>
```

Notes

- The `agent.py` file defines `root_agent` compatible with ADK's `adk run`.
- If `google-adk` is not installed or you just want to inspect the scaffold,
  import `info()` to see the current status.
