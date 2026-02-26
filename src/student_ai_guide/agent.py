"""
Minimal Google ADK agent (bare minimum)

- Uses `google-adk` when available to define a `root_agent`.
- No tools configured; this is a small scaffold matching ADK quickstart.
"""
import os
from typing import List, Callable

# Guarded import: allow repository to be used without installing ADK.
try:
    from google.adk.agents.llm_agent import Agent  # type: ignore
    _HAS_ADK = True
except Exception:
    Agent = None  # type: ignore
    _HAS_ADK = False


def _create_agent_stub():
    """Return a minimal stub object when ADK is not installed."""

    class StudentAICounsellor:
        def __init__(self):
            self.name = "student_ai_counsellor"
            self.description = "Student AI Counsellor (ADK not installed; stub agent)"
            self.model = None

        def run(self, *args, **kwargs):
            raise RuntimeError(
                "google-adk not installed. Install it (`pip install google-adk`) to run this agent."
            )

    return StudentAICounsellor()


# The root_agent is the only required element for an ADK agent project.
# This minimal agent uses no tools and simply defines a short instruction.
if _HAS_ADK:
    root_agent = Agent(
        model="gemini-1.5",
        name="student_ai_counsellor",
        description="Student AI Counsellor - minimal ADK agent (no tools configured)",
        instruction="You are the Student AI Counsellor; do not call external tools unless instructed.",
        tools=[],
    )
else:
    root_agent = _create_agent_stub()


def info() -> str:
    if _HAS_ADK:
        return f"ADK available. Agent: {root_agent.name}, model={getattr(root_agent, 'model', None)}"
    return "ADK not installed. Install 'google-adk' to run the agent."


if __name__ == "__main__":
    print(info())
