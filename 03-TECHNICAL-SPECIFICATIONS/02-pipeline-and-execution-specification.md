# Pipeline and Execution Specification

> **Purpose:** Specify how an execution runs: what it records, its statuses, how tasks are orchestrated and retried, and what each pipeline stage does.
> **Status:** Partially Defined. Statuses, orchestration steps and stage operations are defined; task types, dependencies, retry limits, timeouts and cancellation behavior are pending (ARCH §16 step 3: *"Specify the execution model"*).
> **Sources:** [ARCH](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_platform_architecture.md) §6, §7, §8.4–8.6 · [TEAM](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_team_work_distribution.md) §2, §8
> **Related:** [User Journeys and Workflows](../01-PRODUCT-KNOWLEDGE/04-user-journeys-and-workflows.md) · [Technical Architecture](../01-PRODUCT-KNOWLEDGE/05-technical-architecture.md) · [Data Contracts](01-data-contracts.md) · [Analytical Methods](../04-RESEARCH-AND-ANALYSIS/01-analytical-methods.md)

---

## 1. Project vs Execution

A **Project** is a persistent environment containing configuration and history. An **Execution / Run** is one specific attempt to collect, process and analyze data using a particular configuration version. A project can have many executions ([diagram](../01-PRODUCT-KNOWLEDGE/04-user-journeys-and-workflows.md#4-multiple-executions-per-project)).

### What every execution retains

- The project ID.
- The exact configuration version used.
- Start and end timestamps.
- Overall status.
- Individual task statuses.
- Source-level results and errors.
- References to collected data.
- Analysis results and generated reports.

For the MVP, execution history is limited to **basic run status and timestamps** (TEAM §10).

## 2. Execution Statuses

Suggested lifecycle:

```mermaid
flowchart LR
    DRAFT["Draft"] --> QUEUED["Queued"] --> RUNNING["Running"] --> COMPLETED["Completed"]
```

Additional outcomes: `Partially Completed`, `Failed`, `Cancelled`.

*The source does not say from which states the additional outcomes can be reached. The orchestrator's last step "marks the execution as completed, partially completed, failed or cancelled".*

The system should distinguish a **failed source task** from a **failed overall execution**. A temporary problem with one source should not necessarily prevent processing successful results from other sources.

> **Pending:** the meaning of `Draft` for an execution ([IC-06](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents)) and the exact rule for `Partially Completed`.

## 3. Orchestration

### 3.1. Orchestrator steps

1. Receive an execution request.
2. Load and validate the selected project configuration.
3. Create an execution record.
4. Build tasks and dependencies.
5. Dispatch tasks to workers.
6. Track results and failures.
7. Start downstream stages when prerequisites are satisfied.
8. Mark the execution as completed, partially completed, failed or cancelled.

### 3.2. Task orchestration and retries

```mermaid
flowchart TD
    START["Start collection"] --> TASKS["Create source tasks"]
    TASKS --> PARALLEL["Execute eligible tasks in parallel"]
    PARALLEL --> RESULT{"Task result"}
    RESULT -->|"Success"| SAVE["Save extracted data"]
    RESULT -->|"Temporary failure"| RETRY["Retry according to policy"]
    RESULT -->|"Permanent failure"| ERROR["Record source error"]
    RETRY --> LIMIT{"Retry limit reached?"}
    LIMIT -->|"No"| PARALLEL
    LIMIT -->|"Yes"| ERROR
    SAVE --> AGG["Aggregate results"]
    ERROR --> AGG
    AGG --> PROCESS["Continue processing available data"]
```

### 3.3. Required orchestration capabilities

- Task dependencies.
- Parallel execution where appropriate.
- Retry policies and timeouts.
- Cancellation.
- Progress tracking.
- Error logging.
- Idempotency to avoid accidental duplicate processing.
- Recovery after worker or service failures.

## 4. Acquisition Stage

Retrieves information from configured external sources.

| Component | Responsibility |
|---|---|
| Web Crawler | Discovers and traverses relevant pages within allowed scope |
| Web Scraper | Extracts content and structured information from pages |
| API Connectors | Retrieves data from supported external APIs |
| Source Adapters | Encapsulates source-specific access and extraction logic |

- A connector should have a consistent interface so that the orchestration system can schedule and monitor it without depending on its internal implementation.
- Acquisition validates and normalizes extraction output at the boundary, handles timeouts, missing pages and extraction errors, and records source URLs and collection timestamps (TEAM §2, M3).
- Output: raw / extracted records ([contract](01-data-contracts.md#2-extracted-record)), stored as raw data.
- Collection rules: [Security, Reliability and Compliance §2](../01-PRODUCT-KNOWLEDGE/08-security-reliability-and-compliance.md#2-lawful-and-safe-source-collection).

## 5. Processing Stage

Prepares collected information for analysis. Potential operations:

| Operation | MVP (TEAM §10) |
|---|---|
| Cleaning and normalization | Yes |
| Deduplication | Yes |
| Handling missing or malformed fields | Listed for M4 |
| Data integration | — |
| Classification | Listed for M4 |
| Entity extraction | M4: *"if it supports the selected use case"* (basic entity or keyword extraction) |
| NLP enrichment | — |
| Language and date normalization | — |
| Data-quality checks | Listed for M4 (deliverable) |

"—" means the MVP table does not mention it; it does not mean excluded.

Output: processed records ([contract](01-data-contracts.md#3-processed-record)).

## 6. Analysis and Reporting Stages

- **Analysis** turns processed data into information relevant to the user's objectives: [Analytical Methods](../04-RESEARCH-AND-ANALYSIS/01-analytical-methods.md). Output: [analysis result](01-data-contracts.md#4-analysis-result).
- **Reporting** generates insights and reports and updates the project dashboard: [Functional Architecture §3](../01-PRODUCT-KNOWLEDGE/03-functional-architecture.md#3-reporting-and-presentation-outputs).

## 7. Integration Checks for the Pipeline

The team's integration checkpoints 2–5 verify this pipeline step by step. See [Integration Strategy](../02-PROJECT-PLANNING/04-integration-strategy.md#2-integration-checkpoints).

## 8. Not Yet Defined

- Task types and the dependency graph.
- Retry limits, timeouts and cancellation behavior.
- Idempotency mechanism.
- Where the orchestrator runs and who owns it ([DQ-01](../06-MEETINGS-AND-DECISIONS/open-questions.md#2-decisions-requiring-clarification)).
- Whether Python workers write to the database directly or through the backend API ([DQ-02](../06-MEETINGS-AND-DECISIONS/open-questions.md#2-decisions-requiring-clarification)).
- Where report generation runs and in what format ([DQ-04](../06-MEETINGS-AND-DECISIONS/open-questions.md#2-decisions-requiring-clarification)).
