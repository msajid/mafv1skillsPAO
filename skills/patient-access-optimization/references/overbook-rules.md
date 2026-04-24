# Overbook Rules and Approval Workflow

## Core Principle

**All overbooks require physician approval.** The AI scheduling assistant recommends
overbooks but never autonomously books them.

## Overbook Limits by Physician

| Physician | Max Overbooks/Day (Mon–Thu) | Max Overbooks/Day (Friday) | Preferred Overbook Windows | Notes |
|---|---|---|---|---|
| Dr. Ronney | 3 | 2 | 10:00 AM, 2:00 PM | Allows double/triple booking if approved |
| Dr. Emad | 2 | 1 | End of morning (11:40 AM), End of day (4:40 PM) | Accepts urgent structural referrals same-day |
| Dr. Mousa | 3 | 2 | Morning preferred (8:00–10:00 AM) | Accepts broader range of overbook conditions |

## Overbook Eligibility Criteria

An overbook may be recommended when:

1. The physician has not reached their daily overbook maximum
2. The incoming patient meets priority criteria (P1–P5)
3. The target time slot has a low-complexity patient who can share the slot (double-book)
4. The physician's preferred overbook window is available
5. The clinic has physical room capacity to support the additional patient

An overbook should **not** be recommended when:

1. The physician has reached their daily overbook limit
2. The target slot already has a high-complexity or new patient
3. The physician is in a fellow supervision slot (unless fellow handles the overbook)
4. The day's schedule is already >110% of base capacity
5. No approval pathway is available (physician unreachable)

## Preferred Patient Types for Overbooking

These patient types are better suited for overbook slots (shorter, lower complexity):

| Patient Type | Overbook Suitability | Typical Duration |
|---|---|---|
| Established low-complexity follow-up | High | 10–15 min |
| Post-op discharge follow-up | High | 10–15 min |
| Stable lipid management check | High | 10–15 min |
| Digital / virtual visit | High | 10–15 min |
| Established moderate-complexity | Medium | 15–20 min |
| New patient | Low | 30–40 min — avoid overbooking |
| Complex cardiovascular review | Low | 30–40 min — avoid overbooking |
| Procedure consultation | Low | 25–30 min — avoid overbooking |

## Double-Booking Rules

Double-booking means two patients occupy the same time slot. Rules:

1. At least one of the two patients must be low-complexity (≤15 min visit)
2. The higher-complexity patient is seen first; the lower-complexity patient may wait briefly
3. Maximum double-book depth: 2 patients per slot (3 only with explicit physician approval for Dr. Ronney)
4. Never double-book two new patients in the same slot
5. Never double-book two high-complexity patients
6. Exam room availability must support the double-book

## Triple-Booking Rules

Triple-booking (3 patients in one slot) is allowed **only** for:

- Dr. Ronney, with explicit approval
- When at least 2 of the 3 patients are low-complexity established follow-ups
- Only in the preferred overbook windows (10:00 AM or 2:00 PM)

## Approval Workflow — Phase 1

In Phase 1, the approval workflow is manual:

1. AI recommends the overbook with rationale
2. Scheduler reviews the recommendation
3. Scheduler contacts the physician (secure message, phone, or in-basket)
4. Physician approves or declines
5. Scheduler records the decision
6. If approved, scheduler books the overbook manually
7. If declined, scheduler selects the next-best option or escalates

## Approval Request Format

When routing an overbook for physician approval, include:

```
OVERBOOK APPROVAL REQUEST
─────────────────────────
Physician: Dr. [Name]
Date: [Date]
Proposed Time: [Time]
Current Overbook Count: [N] of [Max]

Incoming Patient: [Name / ID]
Urgency: [Level]
Reason for Visit: [Clinical reason]
Referral Source: [Source]
Patient Type: [New / Established]

Existing Patient in Slot: [Name / ID]
Existing Visit Type: [Type]
Existing Complexity: [Low / Medium / High]

Rationale: [2–3 sentences]
Confidence: [Score]%

☐ Approve   ☐ Decline   ☐ Modify
```

## Overbook Tracking

Track the following for each overbook decision:

- Overbook recommended (yes/no)
- Physician approved (yes/no)
- Overbook executed (yes/no)
- Patient outcome (showed / no-show / rescheduled)
- Physician satisfaction with recommendation
- Schedule disruption impact
