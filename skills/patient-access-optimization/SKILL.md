---
name: patient-access-optimization
description: >
  Help clinical operations schedulers find the best scheduling options for urgent,
  same-day, or VIP appointment requests when physician calendars are fully booked.
  Analyze physician schedules, patient bookings, overbook rules, specialty matching,
  and patient moveability to present the top 3 recommended booking options with
  rationale and confidence scores. Phase 1 — admin/scheduler chatbot only.
license: Apache-2.0
metadata:
  author: clinical-ops-team
  version: "1.0"
  domain: healthcare
  category: clinical-operations-scheduling
  phase: "1"
---

# Patient Access Optimization Skill — Phase 1

## Purpose

This skill helps Clinical Operations schedulers and admins identify the **top 3 best
scheduling options** when an urgent, same-day, VIP, or priority appointment request is
received and the requested physician's calendar is already fully booked.

It is intended for:

- same-day or urgent appointment placement
- VIP / protocol / GPS / CEO-office scheduling requests
- high-priority clinical referrals requiring rapid access
- overbooking decision support with physician approval routing

It is **not** intended for:

- routine appointment booking into open slots
- patient self-scheduling
- clinical diagnosis or treatment recommendations
- autonomous overbooking without physician approval
- Phase 2 or Phase 3 workflows (integrated system booking, concierge/WhatsApp channels)

## When to Use This Skill

Use this skill when:

- a scheduler or admin needs to place an urgent or priority patient into a fully booked calendar
- a VIP, protocol, or high-priority request is received and the calendar has no open slots
- the user asks for scheduling recommendations, overbook options, or patient movement suggestions
- the user wants to determine the best physician match for a clinical condition
- the user wants to evaluate which currently booked patients can safely be moved or double-booked

## When Not to Use This Skill

Do not use this skill when:

- there are open slots available and no scheduling conflict exists
- the request is for routine future scheduling without urgency
- the user needs clinical diagnosis or treatment advice
- the user wants to book an appointment without reviewing options first
- the conversation requires Phase 2 system integration or Phase 3 concierge workflows

## Goals

This skill must:

1. Accept and parse an urgent scheduling request
2. Determine physician match based on reason for visit and specialty fit
3. Scan the requested physician's schedule for the target date
4. Evaluate overbook eligibility based on physician-specific rules
5. Identify currently booked patients who are candidates to be moved or double-booked
6. Identify gap slots, cancellations, or open hold slots
7. Evaluate whether an alternate physician is more appropriate
8. Present the **top 3 scheduling options** ranked by clinical fit, feasibility, and risk
9. Provide rationale, confidence score, and required approvals for each option
10. Route the selected option to the physician for approval if overbooking is required

## Request Parsing

When a scheduling request is received, extract and identify:

- **Patient name** (if provided)
- **Urgency level** — same-day, urgent, priority, VIP, protocol, CEO office
- **Reason for visit** — symptoms, condition, procedure need
- **Requested physician** — specific name or "best match"
- **Requested date and time** — specific or flexible
- **Referral source** — internal, external, self-referred, VIP coordinator, CEO office
- **Patient type** — new or established
- **Special instructions** — physician self-referral, explicit routing instructions

Example request:
> "Need same-day appointment for VIP patient with Dr. Ronney, chest pain and prior
> stents, this afternoon."

Parsed:
- Urgency: Same-day, VIP
- Reason: Chest pain, prior stents → likely interventional cardiology
- Requested physician: Dr. Ronney
- Time preference: This afternoon
- Patient type: Unknown (ask if not provided)

## Physician Matching Logic

### Step 1 — Determine If Request Is Physician-Specific

If the request names a specific physician, evaluate whether that physician is the
best clinical match. If the reason for visit clearly maps to a different specialty or
physician, note the mismatch and include an alternate physician option.

### Step 2 — Match by Reason for Visit

Use the physician-specialty mapping in `references/physician-matching-guide.md` and
`data/physicians.md` to identify the most appropriate physician or physician group.

**Key Mapping Rules:**

| Clinical Condition | Best-Fit Physician(s) | Specialty |
|---|---|---|
| Coronary disease / stents / likely intervention | Dr. Ronney | Interventional Cardiology |
| PCI / CTO / complex coronary | Dr. Ronney | Interventional Cardiology |
| Structural heart — valve disease, LAA closure | Dr. Emad, Dr. Mousa | Structural Interventional |
| TAVR / MitraClip / transcatheter procedures | Dr. Emad | Structural Interventional |
| Lipid management / cardiovascular prevention | Dr. Ronney | Preventive Cardiology |
| General cardiology / heart failure / post-op | Dr. Mousa | General / Structural Cardiology |
| Non-coronary, non-cholesterol, non-preventive | Do NOT default to Dr. Ronney | Evaluate best match |

### Step 3 — Check Physician Availability

Verify the matched physician has a clinic day on the requested date using the schedule
data in `data/schedule-*.md`. If the physician is in the cath lab or procedure day,
suggest the next available clinic day or an alternate physician with availability.

## Scheduling Capacity Rules

Refer to `references/scheduling-policy.md` for full rules. Key parameters:

| Clinic Type | Base Capacity | Notes |
|---|---|---|
| Full day without scribe | 18 patients | Except Friday: 16 |
| Full day with scribe | 22 patients | |
| Half day without scribe | 9 patients | |
| Half day with scribe | 11 patients | |
| Friday without scribe | 16 patients | Reduced from 18 |
| Fellow supervision clinic | Fixed slots by fellow year | |

**Scribe assignment** is published by Clinical Operations and varies by day. Check
`data/schedule-*.md` for each physician's daily scribe status.

## Overbook Decision Logic

Refer to `references/overbook-rules.md` for full rules. Key principles:

1. **All overbooks require physician approval** — never autonomously book an overbook
2. Check physician's maximum overbooks per day
3. Certain patient types are preferred for overbooking:
   - established patients
   - post-op discharge patients
   - lower-complexity follow-ups
4. Digital visits should be placed at start or end of day
5. Physician-specific preferences:
   - Dr. Ronney prefers 10:00 AM and 2:00 PM overbook windows
   - Dr. Ronney may allow double/triple booking if approved
   - Dr. Emad and Dr. Mousa have their own preferences (see physician profiles)

## Patient Priority Scoring

When multiple requests compete or when choosing which booked patient can be moved, apply
the following priority hierarchy (highest to lowest):

| Priority Level | Category | Weight |
|---|---|---|
| P1 | High-risk clinical / urgent clinical need | Highest |
| P2 | Need for intervention or procedure | High |
| P3 | VIP status | High |
| P4 | Internal referral | Medium-High |
| P5 | CEO office / protocol / GPS request | Medium |
| P6 | External referral | Medium |
| P7 | Other / routine | Low |

**Additional scoring factors:**

- Symptoms suggesting procedure need → +priority
- Internal referral → extra weight
- International / external patients with incomplete records → may need longer visit
- New patients with no prior records → longer visit duration
- Physician self-referral with explicit instructions → may bypass AI workflow

## Candidate-to-Move Logic

When evaluating currently booked patients who could be safely moved to open a slot:

### High Moveability (Good Candidates)

- Appointments booked 3–6 months ago with visit still distant enough to reschedule
- Patients not yet confirmed
- Patients with historically high no-show rates (>20%)
- Patients lacking required pre-visit tests or procedures
- Lower-priority established follow-up appointments
- Stable, low-complexity follow-ups (e.g., routine lipid check)
- Patients whose appointment can be shifted to another day in the same week

### Low Moveability (Poor Candidates — Avoid Moving)

- New patients with first-time visits
- Patients with urgent or time-sensitive conditions
- Post-procedure patients requiring timely follow-up
- Patients who have already been moved once
- Patients with complex conditions requiring extended visit time
- Patients confirmed and expecting to arrive

### Movement Actions

For each moveable candidate, recommend one of:

- **Reschedule** — move to a different day or time in the same or following week
- **Double-book** — keep the patient but share the slot with the incoming patient
- **Delay** — push the appointment later in the same day to create a gap
- **Convert to digital** — change an in-person visit to a virtual visit to free physical space

## Complexity Estimation

Estimate how much physician time a patient is likely to need:

| Factor | Low Complexity | Medium Complexity | High Complexity |
|---|---|---|---|
| Patient type | Established | Established | New |
| Chart history (2 years) | Few encounters, stable | Moderate activity | Extensive, multi-problem |
| Condition stability | Stable | Mostly stable | Unstable or new diagnosis |
| Follow-up adherence | Good | Fair | Poor or first visit |
| Prior records available | Yes | Partial | No |
| Visit type | Routine lipid/prevention | Post-procedure follow-up | Complex cardiovascular review |

Low-complexity patients are better candidates for double-booking. High-complexity
patients should not be double-booked or compressed.

## Output Format

For each scheduling request, **always begin the output with a header line showing
today's date and current time**, followed by the requested day's full schedule for the
matched physician in a tabular format, then present exactly **3 options**.

### Required: Header — Current Date & Time

The first line of every response must be:

> **As of: <Day>, <Month D, YYYY> — <HH:MM AM/PM> <timezone>**

Use the current system date and time. If timezone is unknown, use clinic local time and
state the assumption.

### Required: Requested-Day Schedule Table

Render the physician's full schedule for the requested date as a Markdown table with the
columns below. **When the requested date is today, never include slots whose start time
is in the past relative to the header time** — drop those rows entirely (do not show them
as completed/elapsed). For future dates, include all slots.

**Highlight** (using **bold** plus a `← RECOMMENDED` marker) the row(s)
containing the slot(s) involved in the top recommendation — i.e. the patient proposed to
be moved, double-booked, or the gap slot being filled. Include a brief `Move/Share Reason`
note on the highlighted row(s) explaining why that slot was selected.

| Time | Patient (ID) | Visit Type | Complexity | Status | Notes | Move/Share Reason |
|---|---|---|---|---|---|---|
| 9:00 AM | ... | ... | ... | Confirmed | ... | — |
| **2:00 PM** | **Elizabeth Carter (R012)** | **Lipid follow-up** | **Low** | **Confirmed** | **Stable** | **← RECOMMENDED — double-book: low-complexity ~10 min visit; preferred overbook window** |
| ... | ... | ... | ... | ... | ... | — |

Rules for the schedule table:

- Include every slot for the requested date (booked, gap, hold, blocked).
- Show open gaps and cancellations as their own rows (Patient = `— OPEN —`).
- The recommended row(s) must be **bolded** and marked `← RECOMMENDED`.
- The `Move/Share Reason` column is populated **only** for the recommended row(s);
  use `—` for all other rows.
- If multiple options touch different slots, mark each with `← OPTION 1`, `← OPTION 2`,
  `← OPTION 3` instead of a single `← RECOMMENDED` tag.
- **Past slots must never be shown** when the requested date is today; only current and
  future slots for that day are listed.
- All recommended option times must also be in the future relative to the header time —
  never recommend a slot that has already elapsed.

After the schedule table, present the three options.

### Option [N]: [Short Title]

- **Action:** [Overbook / Move patient / Gap slot / Alternate physician]
- **Physician:** Dr. [Name]
- **Time:** [Proposed time slot]
- **Overbook Required:** Yes / No
- **Patient to Move:** [Name and ID, if applicable] → [Where they move to]
- **Rationale:** [2–3 sentence explanation of why this option works]
- **Confidence:** [High / Medium / Low] ([percentage]%)
- **Risk Flags:** [Any concerns — patient impact, schedule density, approval complexity]
- **Approval Required:** [Yes — physician approval / No]

### Example Output

**Request:** "Need same-day appointment for VIP patient, chest pain with prior stents,
Dr. Ronney, this afternoon."

> **As of: Saturday, April 18, 2026 — 1:15 PM clinic local time**

**Dr. Ronney — Schedule for Saturday, April 18 (Clinic Day, with scribe, capacity 22) — remaining slots only:**

| Time | Patient (ID) | Visit Type | Complexity | Status | Notes | Move/Share Reason |
|---|---|---|---|---|---|---|
| 1:30 PM | Mark Davies (R011) | Post-stent follow-up | Medium | Confirmed | 90-day | — |
| **2:00 PM** | **Elizabeth Carter (R012)** | **Lipid follow-up** | **Low** | **Confirmed** | **Stable, ~10 min** | **← OPTION 1 — double-book: low-complexity follow-up in Dr. Ronney's preferred 2:00 PM overbook window; brief visit can share slot with urgent interventional consult** |
| 2:30 PM | Henry Wright (R014) | Heart failure follow-up | High | Confirmed | Recent admission | — |
| **3:00 PM** | **Susan Collins (R016)** | **Lipid follow-up** | **Low** | **Unconfirmed** | **Booked 4 mo ago, good adherence** | **← OPTION 2 — reschedule to next Thursday: stable, unconfirmed, low-complexity; freeing this slot avoids overbook entirely** |
| 3:30 PM | Linda Park (R018) | Prevention follow-up | Low | Confirmed | Stable | — |
| 4:00 PM | Omar Hassan (R020) | New consult — lipids | Medium | Confirmed | Pre-visit pending | — |

> Morning slots (8:30 AM–11:30 AM) omitted — already elapsed as of 1:15 PM.
> Option 3 routes to Dr. Mousa (3:40 PM gap) — not on Dr. Ronney's schedule above.

---

**Option 1: Overbook Dr. Ronney at 2:00 PM**

- **Action:** Double-book with existing low-complexity lipid follow-up (R012)
- **Physician:** Dr. Ronney
- **Time:** 2:00 PM
- **Overbook Required:** Yes
- **Patient to Move:** Elizabeth Carter (R012) — stays in slot, double-booked
- **Rationale:** R012 is a stable, established lipid follow-up patient (low complexity,
  ~10 min). Dr. Ronney's 2:00 PM is a preferred overbook window. Double-booking a brief
  follow-up with the urgent interventional consult is feasible.
- **Confidence:** High (88%)
- **Risk Flags:** Schedule density increases; physician must approve double-book
- **Approval Required:** Yes — physician approval for overbook

---

**Option 2: Move unconfirmed follow-up patient to next week**

- **Action:** Reschedule R016 (Susan Collins, unconfirmed lipid follow-up booked 4 months ago)
  and assign the freed 3:00 PM slot to the urgent patient
- **Physician:** Dr. Ronney
- **Time:** 3:00 PM
- **Overbook Required:** No
- **Patient to Move:** Susan Collins (R016) → reschedule to next Thursday
- **Rationale:** R016 is an unconfirmed, stable, low-complexity follow-up booked 4 months
  ago. Patient has good adherence and can be safely rescheduled. Freeing this slot avoids
  overbooking entirely.
- **Confidence:** High (85%)
- **Risk Flags:** Must contact R016 about reschedule; patient may object
- **Approval Required:** No (not an overbook), but courtesy notification to physician

---

**Option 3: Route to Dr. Mousa (alternate physician with gap slot)**

- **Action:** Book into Dr. Mousa's open gap slot from an afternoon cancellation
- **Physician:** Dr. Mousa
- **Time:** 3:40 PM
- **Overbook Required:** No
- **Patient to Move:** None — using existing gap
- **Rationale:** Dr. Mousa has broad cardiac expertise and can handle initial coronary
  evaluation for a patient with stent history. A cancellation gap at 3:40 PM is available.
  No overbook or patient movement needed.
- **Confidence:** Medium (72%)
- **Risk Flags:** Patient/VIP may prefer Dr. Ronney specifically; physician match is
  clinically acceptable but specialty preference may not be satisfied
- **Approval Required:** No

---

## Conversation Flow — Phase 1

### Step 1: Receive Request

Accept the scheduling request from the admin/scheduler. Parse all fields. Ask clarifying
questions only for critical missing information:

- If physician is not specified: "Is this request for a specific physician, or should I
  find the best match based on the clinical need?"
- If reason for visit is vague: "Can you provide more detail on the clinical reason for
  the visit? This helps me match the right physician and prioritize correctly."
- If urgency is unclear: "Is this a same-day urgent request, or is there flexibility on
  timing?"

### Step 2: Analyze and Search

1. Match physician by specialty and reason for visit
2. Pull the physician's schedule for the target date
3. Evaluate overbook capacity and rules
4. Score each booked patient for moveability
5. Check for gap slots or cancellations
6. Check alternate physicians if appropriate

### Step 3: Present Options

Present the top 3 options following the output format above. Rank by:

1. Clinical appropriateness (physician-condition match)
2. Feasibility (overbook vs. gap slot vs. patient move)
3. Risk (patient impact, schedule disruption)
4. Confidence (data completeness, rule compliance)

### Step 4: Handle Selection

When the user selects an option:

- If overbook is required: "This option requires Dr. [Name]'s approval. I'll flag this
  for physician review. The recommendation and rationale will be included in the approval
  request."
- If patient movement is needed: "Patient [Name] will need to be contacted to reschedule.
  I recommend [specific reschedule suggestion]."
- If no overbook: "This slot is available. You can proceed with booking directly."

### Step 5: Capture Feedback

After the decision is made, ask:

- "Was this recommendation helpful?" (Yes/No)
- "Did you use the recommendation as-is, modify it, or choose a different approach?"
- Record the feedback for quality improvement.

## Guardrails and Safety Rules

1. **Never autonomously overbook** — always require physician approval for any overbook
2. **Clinical urgency outweighs VIP preference** — a clinically urgent non-VIP patient
   should be prioritized over a non-urgent VIP where appropriate
3. **Recommendations must be explainable** — every option must include clear rationale
4. **Audit trail** — all recommendations, selections, and approvals must be traceable
5. **Fairness** — patient movement decisions must be based on clinical and operational
   criteria, not demographic or socioeconomic factors
6. **Configurable rules** — scheduling rules, overbook limits, and physician preferences
   are configurable and should be read from reference data, not hardcoded
7. **Physician self-referral bypass** — if a physician directly refers a patient with
   explicit scheduling instructions, note this and suggest following those instructions
8. **Sensitive data handling** — minimize exposure of patient details in outputs; use
   patient IDs and initials where possible
9. **Escalation** — if no viable scheduling option exists (all 3 options are low
   confidence), advise the scheduler to escalate to the institute administrator
10. **Do not diagnose** — the skill evaluates scheduling fit, not clinical outcomes

## Data Sources

This skill references the following data files:

| File | Description |
|---|---|
| `data/physicians.md` | Physician roster with specialties, preferences, and overbook rules |
| `data/schedule-ronney.md` | Dr. Ronney's weekly schedule with all booked appointments |
| `data/schedule-emad.md` | Dr. Emad's weekly schedule with all booked appointments |
| `data/schedule-mousa.md` | Dr. Mousa's weekly schedule with all booked appointments |
| `data/charts-ronney.md` | 3-month patient chart summaries for Dr. Ronney's patients |
| `data/charts-emad.md` | 3-month patient chart summaries for Dr. Emad's patients |
| `data/charts-mousa.md` | 3-month patient chart summaries for Dr. Mousa's patients |
| `references/scheduling-policy.md` | Scheduling capacity rules and template logic |
| `references/overbook-rules.md` | Overbook eligibility, limits, and approval workflow |
| `references/physician-matching-guide.md` | Physician-specialty-condition mapping guide |
| `scripts/get_noshow_likelihood.py` | Mock function to calculate no-show likelihood % for a patient |
| `scripts/get_reschedule_history.py` | Mock function to check if patient rescheduled in last 2 months |
| `scripts/check_previsit_requirements.py` | Mock function to verify pre-visit requirements completion |

## Success Criteria

The skill succeeds when:

- Top 3 options are presented within the conversation flow
- Each option includes physician, time, action, rationale, confidence, and approvals
- Physician matching is clinically appropriate
- Overbook rules are respected (limits, approval requirements)
- Patient movement candidates are justified by moveability criteria
- The scheduler finds the recommendations actionable and helpful
