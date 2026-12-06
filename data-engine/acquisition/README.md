# Data Acquisition (`data-engine/acquisition/`)

> **Owner:** **Member 3 (M3 — Web Crawling & Scraping)**  
> **Allowed Branch Prefix:** `m3/<feature-name>`

## Your Role in Brief
You retrieve public, permitted external web data safely and turn raw pages/feeds/APIs into validated **`ExtractedRecord`** objects (`contracts/`). Keep everything here **pure Python** (`httpx`, `BeautifulSoup4`/`lxml`, `Trafilatura`, `Playwright`, `feedparser`) implementing `BaseConnector`, testable offline with `pytest` inside `acquisition/tests/`.

## Must-Read Docs Before Coding
1. [Web Sources and Data Collection](../../04-RESEARCH-AND-ANALYSIS/02-web-sources-and-data-collection.md)
2. [Security, Reliability and Compliance §2](../../01-PRODUCT-KNOWLEDGE/08-security-reliability-and-compliance.md#2-lawful-and-safe-source-collection)
3. [Data Contracts](../../03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md)

## Inputs & Outputs
- **Input:** Approved `DataSource` + `ProjectConfig.collection` settings.
- **Output:** List of `ExtractedRecord` (with `record_id`, `source_url`, `collected_at`, `raw_storage_key`) + raw HTML snapshot for MinIO.

## Strict Rules & What You Do NOT Touch
- **Edit ONLY inside:** `data-engine/acquisition/` (and contribute raw sample JSONs to `sample-data/`).
- **Compliance:** Always respect `robots.txt`, rate limits, and terms of service; **never** bypass logins, paywalls, or CAPTCHAs; always enforce the shared SSRF check right before fetching.
- Do **not** touch `backend/`, `frontend/`, `processing/`, `analytics/`, or `reporting/`.
- Always work on an `m3/...` branch and open a PR to `main`.
