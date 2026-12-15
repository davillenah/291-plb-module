# EP-002 Process and utility piping
Harness: `291-plb-module` · Priority: 1 · Status: in progress

## Goal
Size lines for flow and pressure drop.

## Scope
- Line sizing.
- Pressure drop and pump duty.

## Out of scope
What belongs to another harness: it is reached only through the communication contract (rule 9).

## Stories
- [ ] Research of the discipline.
- [x] `pipe-sizing` module, the `line-sizing` of this epic (CHG-001 keeps what is open).
- [ ] `pressure-drop` module.

## Source in EPC-291
none: written for this harness. Ported once, as in `docs/adr/0006-port-from-epc-291.md`.

## Acceptance
- Every story is done with tests; both languages are generated; no design value is hard-coded.
- Norm values are read from `knowledge/standards` and stay `pending review` until a person approves them.
- The example in `examples/` runs the whole pipeline for what this epic covers (rule 19).
