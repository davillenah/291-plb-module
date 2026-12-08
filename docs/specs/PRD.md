# Product requirements

## Purpose
Piping and plumbing engineering harness: produce piping-plumbing engineering calculation reports and data from validated project inputs, with traceable results.

## Users
A designer who owns the project data, and the licensed professional who reviews and signs.

## In scope
- Process and utility piping.
- Water supply.
- Drainage: sewage and stormwater.
- Reports in Spanish or English, rebuilt from templates on every run, and numbered simulations with fictitious data.

## Out of scope
- Pump selection (`291-mec-module`).
- Instruments (`291-ics-module`).
- Approval of engineering.

## Requirements
1. A change in an earlier module propagates through the whole pipeline.
2. Templates hold no project data and are never written by code.
3. Offline runs are reproducible.
4. Nothing private is published to the repository.
5. No norm value is hard-coded: it is read from `knowledge/standards` and stays `pending review` until a person approves it.

## Epics
| ID | Epic | PRD |
|---|---|---|
| EP-001 | Foundation | `docs/specs/epics/EP-001-foundation.md` |
| EP-002 | Process and utility piping | `docs/specs/epics/EP-002-process-and-utility-piping.md` |
| EP-003 | Water supply | `docs/specs/epics/EP-003-water-supply.md` |
| EP-004 | Drainage | `docs/specs/epics/EP-004-drainage.md` |
| EP-005 | Deliverables | `docs/specs/epics/EP-005-deliverables.md` |
| EP-006 | Contracts and integration | `docs/specs/epics/EP-006-contracts-and-integration.md` |
