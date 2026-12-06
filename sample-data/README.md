# Sample Data & Fixtures (`sample-data/`)

> **Status:** Shared Reference Zone  
> **Purpose:** Allow M2, M3, M4, M5, and M6 to develop and test **in parallel** without waiting for upstream teams.

## How We Use This Folder
- **M3** provides realistic sample `ExtractedRecord` JSON files here so **M4** can build cleaning/NLP right away.
- **M4** provides sample `ProcessedRecord` JSON files here so **M5** can build analytics right away.
- **M5** provides sample `AnalysisResult` JSON files here so **M6** and **M2** can build charts and PDF reports right away.

## Rules
- Every fixture file must validate cleanly against `contracts/`.
- Never put real passwords, API keys, or sensitive personal data in sample files.
