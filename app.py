"""
Healthcare Front-Desk Agent — Built with Microsoft Agent Framework v1

A conversational AI agent that handles patient registration, intake, and
appointment preparation for healthcare front-desk workflows. Deployable
to Azure AI Foundry as a hosted agent.

Usage:
    pip install -r requirements.txt
    az login
    python app.py

The agent starts an HTTP dev server (default http://localhost:8080) with
a browser-based chat UI for testing and development.
"""

import importlib.util
import os
from datetime import datetime
from pathlib import Path

from agent_framework import Agent, ContextProvider, SessionContext, AgentSession, Skill, SkillsProvider, SkillScript
from agent_framework.devui import serve
from agent_framework.foundry import FoundryChatClient
from azure.identity.aio import AzureCliCredential, ManagedIdentityCredential
from agent_framework.ag_ui import add_agent_framework_fastapi_endpoint
from dotenv import load_dotenv
import subprocess
import sys
from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from agent_framework._agents import SupportsAgentRun

load_dotenv()

# ---------------------------------------------------------------------------
# Skills Discovery
# ---------------------------------------------------------------------------
# SkillsProvider auto-discovers skill definitions (SKILL.md files) from the
# skills/ directory. Each subdirectory represents one skill with its own
# instructions, reference docs, and assets.


def subprocess_script_runner(skill: Skill, script: SkillScript, args: dict[str, Any] | None = None) -> str:
    """Run a skill script as a local Python subprocess.
    Resolves the script's absolute path from the skill directory, converts
    the ``args`` dict to CLI flags, and returns captured output.
    Args:
        skill: The skill that owns the script.
        script: The script to run.
        args: Optional arguments forwarded as CLI flags.
    Returns:
        The combined stdout/stderr output, or an error message.
    """
    if not skill.path:
        return f"Error: Skill '{skill.name}' has no directory path."
    if not script.path:
        return f"Error: Script '{script.name}' has no file path. Only file-based scripts can be executed locally."
    script_path = Path(skill.path) / script.path
    if not script_path.is_file():
        return f"Error: Script file not found: {script_path}"
    cmd = [sys.executable, str(script_path)]
    # Convert args dict to CLI flags
    if args:
        for key, value in args.items():
            if isinstance(value, bool):
                if value:
                    cmd.append(f"--{key}")
            elif value is not None:
                cmd.append(f"--{key}")
                cmd.append(str(value))
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30,
            cwd=str(script_path.parent),
        )
        output = result.stdout
        if result.stderr:
            output += f"\nStderr:\n{result.stderr}"
        if result.returncode != 0:
            output += f"\nScript exited with code {result.returncode}"
        return output.strip() or "(no output)"
    except subprocess.TimeoutExpired:
        return f"Error: Script '{script.name}' timed out after 30 seconds."
    except OSError as e:
        return f"Error: Failed to execute script '{script.name}': {e}"


skills_provider = SkillsProvider(
    skill_paths=Path(__file__).parent / "skills",
    script_runner=subprocess_script_runner,
)


# ---------------------------------------------------------------------------
# Date/Time Context Provider
# ---------------------------------------------------------------------------
class DateTimeContextProvider(ContextProvider):
    """Injects the current local date and time into the agent context."""

    def __init__(self) -> None:
        super().__init__(source_id="datetime")

    async def before_run(
        self,
        *,
        agent: "SupportsAgentRun",
        session: AgentSession,
        context: SessionContext,
        state: dict[str, Any],
    ) -> None:
        now = datetime.now()
        context.extend_instructions(
            self.source_id,
            f"Current local date and time: {now.strftime('%A, %B %d, %Y %I:%M %p')}",
        )


datetime_provider = DateTimeContextProvider()

# ---------------------------------------------------------------------------
# Azure AI Foundry Configuration
# ---------------------------------------------------------------------------
# Set these values in a .env file (see .env.template for reference).
FOUNDRY_PROJECT_ENDPOINT = os.getenv(
    "FOUNDRY_PROJECT_ENDPOINT"
)  # e.g., "https://<project>.services.ai.azure.com/api/projects/<project-name>"
FOUNDRY_MODEL = os.getenv("FOUNDRY_MODEL", "gpt-4.1-mini")



def get_credential():
    """Return the appropriate Azure credential for the current environment.

    Uses ManagedIdentityCredential when running as a hosted agent in Azure
    (detected via the MSI_ENDPOINT environment variable), and falls back to
    AzureCliCredential for local development (requires ``az login``).
    """
    return ManagedIdentityCredential() if os.getenv("MSI_ENDPOINT") else AzureCliCredential()


# ---------------------------------------------------------------------------
# Agent Definition
# ---------------------------------------------------------------------------

agent = Agent(
    client=FoundryChatClient(
        project_endpoint=FOUNDRY_PROJECT_ENDPOINT,
        model=FOUNDRY_MODEL,
        credential=get_credential(),
    ),
    name="HealthcareFrontDeskAgent",
    instructions="""
                You are a Patient Access Optimization agent for clinical operations.
                You help schedulers and admins find the best way to place urgent,
                same-day, VIP, or high-priority patients into fully booked physician
                calendars.

                Use the patient-access-optimization skill to:
                - Analyze physician schedules and identify overbook or double-book slots
                - Match patients to the most appropriate physician by specialty and condition
                - Evaluate which currently booked patients can safely be moved or rescheduled
                - Present the top 3 scheduling options with rationale, confidence scores,
                  and required physician approvals

                Use the available skill scripts to look up live patient data:
                - get_noshow_likelihood: calculate a patient's no-show likelihood percentage
                - get_reschedule_history: check if a patient rescheduled in the last 2 months
                - check_previsit_requirements: verify whether pre-visit requirements
                  (labs, imaging, forms) are completed

                Do not diagnose conditions or recommend treatments.
                Do not overbook without presenting options and required approvals first.
                """,
    context_providers=[datetime_provider, skills_provider],
)

# ---------------------------------------------------------------------------
# Dev / Production Server
# ---------------------------------------------------------------------------
# Locally: serves a browser-based chat UI on http://localhost:8080.
# In Azure Container Apps: binds to 0.0.0.0:$PORT (set by ingress targetPort).
#_in_azure = bool(os.getenv("CONTAINER_APP_NAME") or os.getenv("MSI_ENDPOINT"))
#serve(
#    entities=[agent],
#    host="0.0.0.0" if _in_azure else "127.0.0.1",
#    port=int(os.getenv("PORT", "8080")),
#    auto_open=not _in_azure,
#)

from fastapi import FastAPI
import uvicorn
fapp = FastAPI(title="Microsoft Agent Framework (Python) - Quickstart")
add_agent_framework_fastapi_endpoint(app=fapp, agent=agent, path="/")

if __name__ == "__main__":
    uvicorn.run("app:fapp", host="0.0.0.0", port=8000, reload=True)