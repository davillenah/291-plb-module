# Product backlog

Macro backlog: one line per epic. Each epic has its PRD with the stories; the stories enter the sprint backlog only when
the epic is started. `CHG` is a change left open by an earlier modification. Priority: 1 highest. Status: open,
in progress, blocked, done. No project data here.

Scope: piping and plumbing engineering harness. One discipline is finished before the next starts.

## Epics
| ID | Epic | Goal | PRD | Priority | Status |
|---|---|---|---|---|---|
| EP-001 | Foundation | Engine ready and the shared facts of every piping-plumbing study in one design basis, fed by standards data. | `docs/specs/epics/EP-001-foundation.md` | 1 | in progress |
| EP-002 | Process and utility piping | Size lines for flow and pressure drop. | `docs/specs/epics/EP-002-process-and-utility-piping.md` | 1 | in progress |
| EP-003 | Water supply | Size building water supply. | `docs/specs/epics/EP-003-water-supply.md` | 2 | open |
| EP-004 | Drainage | Size sewage and stormwater networks. | `docs/specs/epics/EP-004-drainage.md` | 2 | open |
| EP-005 | Deliverables | Issue the documents of the discipline in Spanish and English, rebuilt from templates on every run. | `docs/specs/epics/EP-005-deliverables.md` | 3 | open |
| EP-006 | Contracts and integration | Exchange data with the other harnesses only through the versioned communication contract. | `docs/specs/epics/EP-006-contracts-and-integration.md` | 2 | open |

## Changes
| ID | Change | Impact | Paths | Priority | Status |
|---|---|---|---|---|---|
| CHG-001 | `pipe-sizing` (PLB-MC-01): smallest catalogue size within the velocity and friction limits, Darcy-Weisbach with Colebrook-White (64/Re laminar), transitional flow flagged. Fluid, limits and catalogue are project inputs with their source. Still open: the base standards the owner chose (ASME B31.3, B31.1, ASTM/API 5L) are not in the library, so no wall thickness, no material check and no limits taken from them; pump duty of the `pressure-drop` story; compressible and two-phase flow. | First calculation of the discipline. | `src/pipingplumbingharness/modules/pipe_sizing/` | 1 | in progress |
