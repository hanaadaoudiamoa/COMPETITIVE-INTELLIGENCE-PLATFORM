# Web Sources and Data Collection

> **Purpose:** Describe which kinds of sources the platform supports, how sources are registered or discovered, and the guidance for choosing the prototype's sources.
> **Status:** Partially Defined. Source types and selection guidance exist; **no actual sources, market or competitors have been chosen**.
> **Sources:** [ARCH](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_platform_architecture.md) §4, §5.2, §6.1, §10, §14.4 · [TEAM](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_team_work_distribution.md) §2 (Member 3), §10
> **Related:** [Security, Reliability and Compliance §2](../01-PRODUCT-KNOWLEDGE/08-security-reliability-and-compliance.md#2-lawful-and-safe-source-collection) · [Pipeline and Execution Specification §4](../03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md#4-acquisition-stage) · [Analytical Methods](01-analytical-methods.md)

---

## 1. Supported Source Types

From the wizard (step 4) and the Sources project area:

- User-provided URLs.
- Websites and portals.
- Marketplaces.
- Industry publications and reports.
- Supported external APIs.

A **Data Source** is a website, URL or API registered for a project (`source_type`, `url`, `status`). Each project keeps its own sources and source-specific settings.

## 2. Acquisition Means

Web crawler, web scraper, API connectors and source adapters. See [Pipeline and Execution Specification §4](../03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md#4-acquisition-stage).

## 3. Source Discovery

The platform can support:

- Manual URL entry.
- Automatic source discovery.
- Both approaches.

Automatic discovery should be treated as a **separate capability** with its own validation, relevance and source-safety rules. No option has been formally chosen; the illustrative configuration uses `"collection": { "mode": "manual_sources", "schedule": null }`, and the MVP describes adding *"permitted source URLs"*.

## 4. Choosing Sources for the Prototype

Member 3 is responsible for:

- Selecting a **small, representative set of permitted public sources** for the prototype.
- Studying their page structures and available access methods.
- Implementing crawling within an explicitly allowed scope and extracting a few clearly defined fields.
- Delivering sample raw datasets, extraction schemas and collection logs.

Guidance for the demonstration use case:

- Choose one narrow market and a small number of competitors.
- Select sources that can be accessed and used appropriately.
- Record the limitations of the dataset; avoid presenting incomplete collection as a complete picture of the market.

All collection follows the rules in [Security, Reliability and Compliance §2](../01-PRODUCT-KNOWLEDGE/08-security-reliability-and-compliance.md#2-lawful-and-safe-source-collection).

## 5. Not Yet Defined

- The demonstration market, competitors and source list.
- How a source is verified as "permitted".
- Request-rate values and domain-level policies.
- Fields to extract per source.
- Language handling: the illustrative configuration lists `fr`, `ar` and `en`, but processing support for these languages is not discussed.
