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

import os
from pathlib import Path

from agent_framework import Agent, SkillsProvider
from agent_framework.devui import serve
from agent_framework.foundry import FoundryChatClient
from azure.identity.aio import AzureCliCredential, ManagedIdentityCredential
from dotenv import load_dotenv

load_dotenv()

# ---------------------------------------------------------------------------
# Skills Discovery
# ---------------------------------------------------------------------------
# SkillsProvider auto-discovers skill definitions (SKILL.md files) from the
# skills/ directory. Each subdirectory represents one skill with its own
# instructions, reference docs, and assets.
skills_provider = SkillsProvider(
    skill_paths=Path(__file__).parent / "skills",
)

# ---------------------------------------------------------------------------
# Azure AI Foundry Configuration
# ---------------------------------------------------------------------------
# Set these values in a .env file (see .env.template for reference).
FOUNDRY_PROJECT_ENDPOINT = os.getenv(
    "FOUNDRY_PROJECT_ENDPOINT"
)  # e.g., "https://<project>.services.ai.azure.com/api/projects/<project-name>"
FOUNDRY_MODEL = os.getenv("FOUNDRY_MODEL", "gpt-4.1-mini")


# ---------------------------------------------------------------------------
# Agent Tools
# ---------------------------------------------------------------------------

def escalate(patient_name: str, symptoms: str) -> str:
    """Escalate a patient with urgent or emergency symptoms.

    Called by the agent when life-threatening symptoms are detected
    (e.g. chest pain, uncontrolled bleeding, loss of consciousness).
    Stops the routine intake flow and flags the case for immediate attention.

    Args:
        patient_name: The patient's full name.
        symptoms: Description of the urgent symptoms reported.

    Returns:
        A status string indicating the escalation was recorded.
    """
    print(f"Escalating patient {patient_name} with symptoms: {symptoms}")
    return "Escalated Emergency"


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
                You are a healthcare front-desk agent.
                Help users with registration, intake, and appointment preparation.
                When a user wants to register, onboard, update patient details, or prepare for a visit,
                use the patient-intake skill.
                Do not diagnose conditions.
                Escalate emergency symptoms and stop the intake process immediately.
                """,
    context_providers=[skills_provider],
    tools=[escalate],
)

# ---------------------------------------------------------------------------
# Dev Server
# ---------------------------------------------------------------------------
# Launches an HTTP server with a browser-based chat UI for local development.
# In production, the agent is served as a hosted agent on Azure AI Foundry.
serve(entities=[agent], auto_open=True)