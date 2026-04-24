# Healthcare Front-Desk Agent

A conversational AI agent that helps clinical operations schedulers find the **top 3 best scheduling options** for urgent, same-day, VIP, or high-priority appointment requests when physician calendars are fully booked. Built with [Microsoft Agent Framework v1](https://github.com/microsoft/agent-framework) and deployable to [Azure AI Foundry](https://learn.microsoft.com/azure/ai-foundry/) as a hosted agent.

## Features

- **Patient Access Optimization** — Analyzes physician schedules, evaluates overbook/double-book eligibility, identifies move candidates, and presents ranked scheduling options with rationale and confidence scores.
- **Specialty-Aware Routing** — Matches patients to the most appropriate physician based on visit reason and specialty fit using a defined matching guide.
- **Live Patient Lookups** — Skill scripts compute no-show likelihood, reschedule history (2-month window), and pre-visit requirement readiness on demand.
- **Date/Time Context** — Custom `DateTimeContextProvider` injects the current local date/time into every agent run so scheduling reasoning is anchored to "today."
- **Skill-Based Architecture** — Auto-discovers skills from the `skills/` directory (SKILL.md + reference docs + Python scripts), making it easy to add new capabilities.
- **Dual Credential Strategy** — Automatically uses Managed Identity in Azure and Azure CLI credentials for local development.

## Project Structure

```
├── app.py                                          # Agent entry point
├── agent.yaml                                      # Deployment manifest for Azure AI Foundry
├── requirements.txt                                # Python dependencies
├── Dockerfile                                      # Container image for deployment
├── .env.template                                   # Environment variable template
└── skills/
    └── patient-access-optimization/
        ├── SKILL.md                                # Skill definition & instructions
        ├── data/
        │   ├── physicians.md                       # Physician roster (Ronney, Emad, Mousa)
        │   ├── schedule-ronney.md                  # Weekly schedule (Apr 13–17, 2026)
        │   ├── schedule-emad.md
        │   ├── schedule-mousa.md
        │   ├── charts-ronney.md                    # Patient chart summaries
        │   ├── charts-emad.md
        │   └── charts-mousa.md
        ├── references/
        │   ├── overbook-rules.md                   # Per-physician overbook limits
        │   ├── physician-matching-guide.md         # Condition → physician routing
        │   └── scheduling-policy.md                # General capacity rules
        └── scripts/
            ├── get_noshow_likelihood.py            # Mock no-show risk calculator
            ├── get_reschedule_history.py           # Mock 2-month reschedule lookup
            └── check_previsit_requirements.py     # Mock pre-visit readiness checker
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

| Variable                          | Description                                             | Example                                       |
| --------------------------------- | ------------------------------------------------------- | --------------------------------------------- |
| `FOUNDRY_PROJECT_ENDPOINT`        | Your Azure AI Foundry project endpoint URL              | `https://my-project.services.ai.azure.com/…`  |
| `FOUNDRY_MODEL_DEPLOYMENT_NAME`   | Model deployment name                                   | `gpt-4.1-mini`                                |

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

| Configuration               | Description                                            |
| --------------------------- | ------------------------------------------------------ |
| **Debug Agent HTTP Server** | Attaches debugger to the HTTP server + Agent Inspector |
| **Debug Agent in Terminal** | Attaches debugger to the CLI-mode agent                |

Both use [debugpy](https://github.com/microsoft/debugpy) on port `5679`.

## Docker

```bash
# Build the image
docker build -t healthcare-front-desk-agent .

# Run the container
docker run -p 8080:8080 \
  -e FOUNDRY_PROJECT_ENDPOINT="<your-endpoint>" \
  -e FOUNDRY_MODEL_DEPLOYMENT_NAME="gpt-4.1-mini" \
  healthcare-front-desk-agent
```

## Deploying to Azure AI Foundry

Build and push the Docker image to your container registry, then deploy as a hosted agent to Azure AI Foundry. See the [Hosted Agents documentation](https://learn.microsoft.com/azure/ai-foundry/agents/concepts/hosted-agents) for details.

The `agent.yaml` file contains the deployment manifest with the required environment variables and protocol configuration.

## Skill: Patient Access Optimization

Located at [skills/patient-access-optimization/SKILL.md](skills/patient-access-optimization/SKILL.md). The skill is **Phase 1** — admin/scheduler chatbot only (no autonomous booking).

### Physician Roster

The current dataset covers three cardiologists with deliberately diverse subspecialties so the agent must reason about routing:

| Physician            | ID      | Specialty                              | Subspecialties                                                              |
| -------------------- | ------- | -------------------------------------- | --------------------------------------------------------------------------- |
| **Dr. Ahmad Ronney** | PHY-001 | Interventional Cardiology              | Lipids, Prevention, PCI, Coronary Stenting, CTO, Complex Coronary           |
| **Dr. Tarek Emad**   | PHY-003 | Structural Interventional Cardiology   | TAVR, MitraClip, LAA Closure, Valve Disease, Adult Congenital Structural    |
| **Dr. Fadi Mousa**   | PHY-005 | General Cardiology / Structural Heart  | Heart Failure, Post-Op Management, Broad Cardiac, Default ambiguous cases   |

Schedules are loaded for the week of **April 13–17, 2026**.

### Skill Capabilities

The agent uses this skill to:

- Analyze physician schedules and identify overbook or double-book slots
- Match patients to the most appropriate physician by specialty and condition
- Evaluate which currently booked patients can safely be moved or rescheduled
- Present the top 3 scheduling options with rationale, confidence scores, and required physician approvals

### Skill Scripts

Three Python scripts run as local subprocesses to provide live patient data:

| Script                            | Purpose                                                                     |
| --------------------------------- | --------------------------------------------------------------------------- |
| `get_noshow_likelihood.py`        | Calculate no-show likelihood % from history, confirmation status, and risk  |
| `get_reschedule_history.py`       | Check whether a patient rescheduled within the last 2 months                |
| `check_previsit_requirements.py`  | Verify whether labs, imaging, and forms are completed before a visit        |

### Custom Context Provider

`DateTimeContextProvider` (defined in `app.py`) implements the Agent Framework `ContextProvider` interface and injects `Current local date and time: …` into every run via `context.extend_instructions(...)` in the `before_run` hook. This anchors all scheduling reasoning to the actual current date.

## Sample Test Prompts

The following prompts test the agent's ability to recommend the **top 3 candidates to move or double-book** when a physician's calendar is full. Each prompt targets a different physician, urgency type, day, and clinical scenario to maximize coverage.

### Test 1 — VIP Same-Day, Interventional (Dr. Ronney)

**Prompt:**
> Need same-day VIP appointment with Dr. Ronney this afternoon. Patient is a 62 y/o male with chest pain and prior LAD stent, referred from CEO office. His calendar is full. Give me the top 3 candidates currently booked with Ronney today that I can move or double-book over.

**Expected output:**
- Confirms specialty match (chest pain + prior stent → Interventional → Ronney correct)
- Pulls today's `schedule-ronney.md`, checks overbook max (3 Mon–Thu / 2 Fri) and preferred windows (10 AM, 2 PM)
- Returns **3 ranked candidates** from Ronney's booked patients, each with:
  - Patient name + appointment time
  - Move-vs-double-book recommendation
  - Moveability rationale (e.g., routine lipid follow-up, high no-show history, missing pre-visit labs, booked 4+ months ago)
  - Confidence score (High/Med/Low)
  - Required approval (Dr. Ronney sign-off since overbook)
- Flags any P1/non-moveable patients explicitly excluded (e.g., post-PCI 30-day follow-up)

---

### Test 2 — Structural Urgent Referral (Dr. Emad, Wednesday)

**Prompt:**
> Urgent internal referral for severe aortic stenosis, TAVR workup. Need Dr. Emad on Wednesday. Clinic is full. What are the top 3 patients I can shift or double-book?

**Expected output:**
- Confirms Emad is correct match (TAVR/structural)
- Notes Wednesday = full day with scribe Angela Cruz, capacity 22, overbook max 2, preferred windows 11:40 AM / 4:40 PM, double-book only (no triple)
- **Top 3 candidates** from `charts-emad.md` / `schedule-emad.md`:
  - Prefer double-book at 11:40 AM or 4:40 PM windows
  - Moveable established follow-ups, non-confirmed appts, low-complexity valve surveillance
  - Each with rationale + confidence + approval requirement
- Notes that since overbook cap is 2, third option may be a **move** (reschedule to Monday) rather than double-book

---

### Test 3 — Ambiguous Cardiac, Friday (Dr. Mousa)

**Prompt:**
> Same-day request, Friday, patient with shortness of breath and lower-extremity edema, possible heart failure. No specific physician requested. Schedule is packed. Top 3 move/double-book candidates.

**Expected output:**
- Routes to **Dr. Mousa** (heart failure / general cardiology / default for ambiguous cardiac)
- Friday = full day with scribe Rosa Medina, capacity 22, overbook max 2 (Friday reduced), preferred morning 8–10 AM
- **Top 3 candidates** from `charts-mousa.md`:
  - Stable post-op follow-ups, routine structural surveillance, digital-eligible visits
  - Mix of move (to Thursday) and double-book at AM window
  - Each with rationale, confidence, approval routing to Dr. Mousa
- Explicitly does **not** route to Ronney (non-coronary/non-prevention)

---

### Test 4 — Mismatch Detection (Wrong Physician Requested)

**Prompt:**
> Protocol patient requesting Dr. Ronney on Thursday for valve disease evaluation, possible MitraClip candidate. Calendar full. Give me top 3 candidates to move or double-book.

**Expected output:**
- **Flags physician mismatch:** valve / MitraClip → Dr. Emad, not Ronney
- Presents **two candidate sets**:
  1. Top 3 in **Dr. Emad's** Thursday half-day AM (correct specialty, capacity 9, overbook max 2)
  2. Top 3 in **Dr. Ronney's** Thursday full day (if requester insists on original physician)
- Recommends Emad as primary option with higher confidence; Ronney as fallback with mismatch warning
- Each candidate with move/double-book call, rationale, confidence, approval path

---

### Test 5 — New External Patient, Half-Day Constraint (Dr. Mousa, Tuesday AM)

**Prompt:**
> External referral, new patient, complex post-CABG with multiple comorbidities, wants Dr. Mousa Tuesday. Half-day is full. Top 3 move/double-book options.

**Expected output:**
- Confirms Mousa appropriate (post-op cardiac)
- Notes Tuesday = **half-day AM, no scribe, capacity 9**, overbook max 3 Mon–Thu, morning window preferred
- Flags new + external + incomplete records → **longer visit duration needed** → recommend move over double-book where possible
- **Top 3 candidates** from Mousa's Tuesday AM:
  - Established low-complexity follow-ups (best move candidates)
  - High no-show history patients
  - Routine surveillance shiftable to Thursday/Friday
- Each with: candidate name/time, action (move preferred), rationale, confidence, approval requirement
- Notes constrained capacity = lower overall confidence; flags risk of running over half-day

---

**Coverage matrix:**

| Test | Physician      | Day    | Urgency           | Tests                                              |
| ---- | -------------- | ------ | ----------------- | -------------------------------------------------- |
| 1    | Ronney         | Today PM | VIP/CEO         | Preferred windows, triple-book allowance           |
| 2    | Emad           | Wed    | Urgent internal   | Double-only cap, structural matching               |
| 3    | Mousa          | Fri    | Same-day, no MD   | Default routing, Friday capacity reduction         |
| 4    | Ronney → Emad  | Thu    | Protocol          | Mismatch detection, dual candidate set             |
| 5    | Mousa          | Tue AM | External new pt   | Half-day capacity, new-pt visit length             |

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

This project is licensed under the [Apache License 2.0](LICENSE).
