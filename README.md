# Healthcare Front-Desk Agent

A conversational AI agent that handles **patient registration**, **intake**, and **appointment preparation** for healthcare front-desk workflows. Built with [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) and deployable to [Azure AI Foundry](https://learn.microsoft.com/azure/ai-foundry/) as a hosted agent.

## Features

- **Patient Intake** — Collects and validates registration information (name, DOB, contact, insurance, referral details) through guided conversation.
- **Emergency Escalation** — Detects life-threatening symptoms (chest pain, uncontrolled bleeding, loss of consciousness, etc.) and immediately escalates, halting routine intake.
- **Consent Handling** — Requests and records patient consent for data collection and optional communication preferences before proceeding.
- **Skill-Based Architecture** — Uses auto-discovered skills from the `skills/` directory, making it easy to add new capabilities.
- **Dual Credential Strategy** — Automatically uses Managed Identity in Azure and Azure CLI credentials for local development.

## Project Structure

```
├── app.py                          # Agent entry point
├── agent.yaml                      # Deployment manifest for Azure AI Foundry
├── requirements.txt                # Python dependencies
├── Dockerfile                      # Container image for deployment
├── .env.template                   # Environment variable template
├── skills/
│   └── patient-intake/
│       ├── SKILL.md                # Skill definition & instructions
│       ├── assets/
│       │   └── consent-template.md # Consent message templates
│       └── references/
│           └── intake-policy.md    # Intake policy & validation rules
└── .vscode/
    ├── launch.json                 # Debug configurations
    └── tasks.json                  # VS Code task definitions
```

## Prerequisites

- Python 3.10+
- An [Azure AI Foundry](https://learn.microsoft.com/azure/ai-foundry/) project with a model deployment (e.g. `gpt-4.1-mini`, `gpt-4o`)
- Azure CLI installed and authenticated (`az login`)

## Setup

```bash
# Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS / Linux

# Install dependencies
pip install -r requirements.txt
```

## Configuration

Copy `.env.template` to `.env` and fill in your values:

```bash
cp .env.template .env
```

| Variable                   | Description                                             | Example                                     |
| -------------------------- | ------------------------------------------------------- | ------------------------------------------- |
| `FOUNDRY_PROJECT_ENDPOINT` | Your Azure AI Foundry project endpoint URL              | `https://my-project.services.ai.azure.com/…` |
| `FOUNDRY_MODEL`            | Model deployment name                                   | `gpt-4.1-mini`                              |

## Running Locally

### HTTP Server (browser UI)

```bash
python app.py
```

Opens a browser-based chat interface at `http://localhost:8080` for testing and development.

### CLI Mode

Use the VS Code task **"Run Agent in Terminal"** or run:

```bash
python -m agentdev run app.py --cli
```

## Debugging

Two VS Code debug configurations are provided in `.vscode/launch.json`:

| Configuration               | Description                                         |
| --------------------------- | --------------------------------------------------- |
| **Debug Agent HTTP Server** | Attaches debugger to the HTTP server + Agent Inspector |
| **Debug Agent in Terminal** | Attaches debugger to the CLI-mode agent             |

Both use [debugpy](https://github.com/microsoft/debugpy) on port `5679`.

## Docker

```bash
# Build the image
docker build -t healthcare-front-desk-agent .

# Run the container
docker run -p 8080:8080 \
  -e FOUNDRY_PROJECT_ENDPOINT="<your-endpoint>" \
  -e FOUNDRY_MODEL="gpt-4.1-mini" \
  healthcare-front-desk-agent
```

## Deploying to Azure AI Foundry

Build and push the Docker image to your container registry, then deploy as a hosted agent to Azure AI Foundry. See the [Hosted Agents documentation](https://learn.microsoft.com/azure/ai-foundry/agents/concepts/hosted-agents) for details.

The `agent.yaml` file contains the deployment manifest with the required environment variables and protocol configuration.

## Skills

### Patient Intake (`skills/patient-intake/`)

Handles new-patient registration, returning-patient updates, and pre-visit intake. Key capabilities:

- Collects required fields: name, date of birth, mobile number, patient type, visit reason
- Collects optional fields: email, address, insurance, referral, emergency contact, language preference
- Validates input formats (date, phone, email)
- Captures patient consent before proceeding
- Escalates emergency symptoms immediately
- Produces a structured handoff summary

See [skills/patient-intake/SKILL.md](skills/patient-intake/SKILL.md) for the full skill definition.

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

This project is licensed under the [Apache License 2.0](LICENSE).
