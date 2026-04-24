# Scheduling Capacity Policy

## Overview

This document defines the scheduling capacity rules for physician clinic templates.
All scheduling recommendations MUST respect these rules.

## Clinic Template Capacity

| Clinic Type | Base Patient Capacity | Notes |
|---|---|---|
| Full day — no scribe | 18 patients | Standard Mon–Thu |
| Full day — with scribe | 22 patients | Scribe allows higher throughput |
| Full day — Friday, no scribe | 16 patients | Reduced Friday capacity |
| Full day — Friday, with scribe | 20 patients | Friday with scribe adjustment |
| Half day — no scribe | 9 patients | Morning or afternoon only |
| Half day — with scribe | 11 patients | Morning or afternoon only |
| Fellow supervision clinic | Per fellow year | Fixed slot count; see below |

## Slot Duration

| Visit Type | Duration | Slots Consumed |
|---|---|---|
| Established follow-up | 20 minutes | 1 |
| New patient | 40 minutes | 2 |
| Procedure consultation | 30 minutes | 1.5 (rounded to 2) |
| Pre-op evaluation | 30 minutes | 1.5 (rounded to 2) |
| Post-op follow-up | 20 minutes | 1 |
| Digital / virtual visit | 15–20 minutes | 1 |
| Lipid management follow-up | 20 minutes | 1 |

## Clinic Hours

| Session | Time Range | Slot Count (20-min intervals) |
|---|---|---|
| Morning | 8:00 AM – 12:00 PM | 12 slots |
| Afternoon | 1:00 PM – 5:00 PM | 12 slots |
| Full day | 8:00 AM – 5:00 PM | 24 slots |

Actual patient count is lower than raw slot count because new patients and consultations
consume multiple slots.

## Scribe Assignment

- Scribe assignments are published weekly by Clinical Operations
- Scribe availability changes the daily capacity ceiling
- If a scribe calls out, capacity reverts to the no-scribe template
- Each physician's daily scribe status is recorded in the schedule data files

## Fellow Supervision Clinics

- Fellow clinics have a fixed number of supervisable slots depending on fellow year
- PGY-1: 4 fellow slots per half day
- PGY-2: 5 fellow slots per half day
- PGY-3+: 6 fellow slots per half day
- Fellow slots are in addition to the physician's own patient slots
- Attending must be available to co-sign all fellow encounters

## Schedule Template Rules

1. Each physician has a weekly template defining which days are clinic vs. cath lab vs. procedure
2. Clinic days have a defined capacity based on clinic type and scribe status
3. Non-clinic days (cath lab, procedure) have zero clinic appointment capacity
4. Template overrides may exist for holidays, conferences, or PTO
5. Gap slots from cancellations are immediately available for booking

## Digital Visit Placement

- Digital visits should be placed at the **start** or **end** of the clinic day
- Preferred morning digital slot: 8:00 AM
- Preferred afternoon digital slot: 4:40 PM (last slot)
- Digital visits should not be inserted mid-day unless no other option exists
- Digital visits free physical exam room capacity

## Capacity Utilization Targets

| Metric | Target |
|---|---|
| Daily fill rate | ≥ 95% of template slots |
| Overbook rate | ≤ 15% of base capacity |
| No-show rate (acceptable) | ≤ 10% |
| Same-day accommodation rate | ≥ 80% of urgent requests |
