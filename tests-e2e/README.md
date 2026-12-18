# End-to-End Integration Tests (`tests-e2e/`)

> **Owner:** **Member 6 (M6 — Integration & QA Coordinator)**  
> **Allowed Branch Prefix:** `m6/<feature-name>`

## Your Role Here
Coordinate the **5 incremental integration checkpoints** across M1–M6 ([Integration Strategy §2](../02-PROJECT-PLANNING/04-integration-strategy.md#2-integration-checkpoints)) and maintain end-to-end verification scenarios proving the full flow works from project creation → execution → collection → processing → analysis → dashboard & PDF report.

## Rules
- Individual module unit tests stay inside each member's own `tests/` folder (`backend/tests/`, `data-engine/*/tests/`, `frontend/tests/`).
- Only full cross-layer integration scenarios live here.

The scenarios and their current state are in [SCENARIOS.md](SCENARIOS.md).
