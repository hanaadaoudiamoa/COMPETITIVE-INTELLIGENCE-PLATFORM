# Open Questions

> **Purpose:** Track the remaining domain and operational choices needed before full parallel feature implementation.
> **Status:** Active checklist.
> **Related:** [Decision Log](decision-log.md)

---

## 1. Decisions Requiring Team Confirmation

| ID | Question | Impact |
|---|---|---|
| DQ-05 | Which course dates govern the six-week schedule? | Sets concrete milestone dates in [Development Roadmap](../02-PROJECT-PLANNING/03-development-roadmap.md) |
| DQ-08 | Which 1–2 additional analytical modules will be built alongside Competitor Comparison? | Choose from Price Monitoring, Trend Detection, or Basic SWOT once `DQ-09` is picked |
| DQ-09 | Which demonstration market, 3–5 competitors, and permitted public sources will be used? | Required before finalizing per-source extraction schemas in `contracts/` and M3 adapters |

---

## 2. Implementation Details to Supply During Week 1

| Area | Details to Confirm |
|---|---|
| Product & Domain | Demonstration market, competitors, and permitted URLs (`DQ-09`) · Course deadline and grading criteria · Exact `PROJECT.status` enum values |
| Analytics & NLP | Final additional MVP module(s) (`DQ-08`) · Whether Arabic (`ar`) NLP is required alongside `fr`/`en` · Whether an LLM API (e.g., Gemini / OpenAI / Ollama) will be used for structured extraction & SWOT |
| Execution & Security Tuning | Concrete retry counts, backoff delays, per-task timeouts, domain rate limits, and data-retention period |
| Team | Member names (`M1`–`M6`) · Representative fixtures in `sample-data/` once `DQ-09` is chosen |
