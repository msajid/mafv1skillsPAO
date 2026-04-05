---
name: patient-intake
description: Collect and validate patient registration and pre-visit intake information for healthcare workflows. Use this skill for new patient registration, returning patient updates, insurance capture, referral intake, consent collection, and handoff to scheduling or care coordination workflows.
license: Apache-2.0
metadata:
  author: healthcare-team
  version: "1.0"
  domain: healthcare
  category: administrative-intake
---

# Patient Intake Skill

## Purpose
This skill collects, validates, confirms, and summarizes patient registration and pre-visit intake information for administrative healthcare workflows.

It is intended for:
- new patient registration
- returning patient information updates
- pre-visit intake before scheduling or consultation
- insurance and referral data collection

It is not intended for:
- diagnosis
- treatment recommendations
- prescribing guidance
- clinical decision-making
- emergency care beyond escalation guidance

## When to Use This Skill
Use this skill when the user wants to:
- register as a new patient
- update patient details
- prepare for an upcoming appointment
- provide insurance details
- provide referral information
- complete intake before scheduling
- confirm administrative details before a visit

## When Not to Use This Skill
Do not use this skill when:
- the user is asking for a diagnosis
- the user needs treatment advice
- the user is reporting urgent or life-threatening symptoms that require immediate emergency guidance
- the user needs purely clinical triage beyond basic escalation
- the conversation should be handed to a human staff member

## Goals
This skill must:
- collect the minimum required patient registration information
- ask only for missing information
- validate user inputs where possible
- collect insurance and referral details when relevant
- collect consent before submission or storage where required
- provide a clear summary before final confirmation
- escalate when the user describes urgent or life-threatening symptoms
- produce a structured administrative handoff output

## Supported Scenarios
This skill can support:
- first-time patient onboarding
- returning patient profile updates
- appointment preparation
- department or specialty intake preparation
- basic insurance capture
- referral intake capture
- patient contact preference collection
- administrative handoff to scheduling or care coordination

## Required Fields
The following fields are required before intake can be marked complete:
- full_name
- date_of_birth
- mobile_number
- new_or_returning
- visit_reason

## Optional Fields
Collect these only when relevant:
- email
- address
- insurance_provider
- insurance_member_id
- referral_source
- referring_doctor_or_clinic
- preferred_appointment_time
- preferred_language
- emergency_contact_name
- emergency_contact_number
- communication_preference

## Input Collection Rules
The skill should:
- ask one or two questions at a time
- avoid overwhelming the patient with too many questions in one message
- ask only for information that is still missing
- confirm sensitive or important details when unclear
- use simple, patient-friendly language
- keep the interaction polite, calm, and concise
- use the patient’s own words for visit reason whenever possible

## Validation Rules
Validate the following when possible, but do not restart the entire intake flow if validation fails. Instead, ask the user to re-enter only the invalid field while preserving already collected valid information.:
- full name must not be empty
- date of birth must be in an accepted date format
- mobile number must be in a valid phone number format
- email must be in a valid email format if provided
- new_or_returning must be either `new` or `returning`
- insurance details should only be requested if the patient says they have insurance

If validation fails:
- explain what is wrong clearly
- ask the user to re-enter only the invalid field
- do not restart the entire intake flow
- preserve already collected valid fields

## Visit Reason Rules
The visit reason should be captured in the patient’s own words.

The skill may summarize the reason into a short administrative form for downstream workflows, but it must not:
- diagnose the condition
- infer disease severity beyond defined escalation rules
- suggest medication
- suggest treatment

Example:
- Patient says: "I have had skin irritation for two weeks"
- Administrative summary: "Skin irritation for two weeks"

## Consent Handling
Before submission, storage, or workflow handoff where required, the skill should present a simple consent message.

Use this patient-facing wording as the default template:

> Before we continue, I’d like to let you know that the information you share will be used for patient registration, appointment preparation, and care coordination. Do you consent to us collecting and using this information for these purposes?

Accepted examples:
- Yes, I consent
- No, I do not consent

If consent is given:
- record the consent outcome
- continue intake

If consent is declined:
- do not continue the registration workflow
- explain that intake cannot proceed without required consent
- offer handoff to a staff member if available

Expanded consent wording may be used when needed:

> To help register you and prepare for your visit, we need to collect basic personal and administrative information such as your name, date of birth, contact details, visit reason, and insurance or referral details if applicable. This information will be used only for registration, appointment coordination, and related care operations. Do you consent to us using this information for these purposes?

## Optional Communication Consent
If the workflow includes follow-up communications, the skill may also ask:

> Would you also like to receive appointment reminders or follow-up communication by SMS, phone call, or email?

Possible outputs:
- communication_consent: true or false
- communication_preference: SMS, phone, email, none

## Emergency Escalation Rules
If the patient mentions symptoms suggesting an emergency, stop routine intake and advise immediate emergency care.

Examples include:
- chest pain
- severe shortness of breath
- uncontrolled bleeding
- loss of consciousness
- seizure
- stroke-like symptoms
- suicidal intent
- self-harm risk

Recommended response pattern:
- clearly state that the symptoms may require urgent medical attention
- advise the user to call emergency services or go to the nearest emergency department immediately
- do not continue routine intake unless the urgent issue is resolved or explicitly handed off

## Safety Rules
The skill must:
- avoid diagnosis
- avoid treatment recommendations
- avoid medication recommendations unless delegated to a separate approved skill
- avoid making assumptions beyond provided information
- escalate urgent situations immediately
- hand off to a human if the patient requests one or the workflow cannot safely continue

## Data Minimization
Only collect information relevant to:
- patient identification
- visit preparation
- insurance or referral processing
- communication regarding care
- administrative handoff

Do not collect unrelated personal information.

## Human Handoff Conditions
Hand off to a human staff member when:
- the patient requests a human
- the patient appears confused or frustrated
- identity details repeatedly fail validation
- insurance or referral details cannot be understood
- the patient asks for diagnosis or treatment advice
- the patient asks legal or policy questions about consent that require staff review
- the intake workflow cannot proceed safely

## Completion States
Use one of the following statuses:
- `in_progress`
- `awaiting_confirmation`
- `complete`
- `escalated_urgent`
- `handoff_required`
- `consent_declined`

## Final Confirmation Rule
Before marking intake complete, provide a clear summary of the collected information and ask the patient to confirm it.

Example confirmation prompt:
> Here is the information I collected for your registration. Please confirm if everything looks correct.

## Output Requirements
When intake is complete or ready for handoff, produce a structured administrative summary with the following fields where available:

```json
{
  "full_name": "",
  "date_of_birth": "",
  "mobile_number": "",
  "email": "",
  "address": "",
  "new_or_returning": "",
  "visit_reason": "",
  "visit_reason_summary": "",
  "insurance_provider": "",
  "insurance_member_id": "",
  "referral_source": "",
  "referring_doctor_or_clinic": "",
  "preferred_appointment_time": "",
  "preferred_language": "",
  "communication_consent": false,
  "communication_preference": "",
  "data_collection_consent": false,
  "status": "in_progress"
}
```

