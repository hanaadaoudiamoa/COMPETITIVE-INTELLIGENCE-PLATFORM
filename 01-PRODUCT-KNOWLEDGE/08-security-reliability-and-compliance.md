# Security, Reliability and Compliance

> **Purpose:** Gather in one place every security, safe-collection, reliability and compliance requirement found in the sources.
> **Status:** Defined as principles. Concrete values (rate limits, retry limits, timeouts, retention periods) and enforcement points are not defined.
> **Sources:** [ARCH](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_platform_architecture.md) §3, §6.1, §12 · [TEAM](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_team_work_distribution.md) §2 (Member 3), §6 (Git rules)
> **Related:** [Data Architecture §5 (Data Governance)](06-data-architecture.md#5-data-governance) · [Web Sources and Data Collection](../04-RESEARCH-AND-ANALYSIS/02-web-sources-and-data-collection.md) · [Pipeline and Execution Specification](../03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md)

---

These concerns should be considered **from the beginning rather than added at the end**. Security by design is one of the platform's architectural principles.

## 1. Application Security

- Secure authentication and password handling.
- Role-based access control.
- Workspace and project authorization checks.
- Authorization enforced by the backend and checked for every relevant operation.
- Platform administration does not automatically imply unrestricted access to private project content.
- Protection of API credentials and secrets.
- Secure file access.
- Audit logs for important operations.

### Secrets in the repository (TEAM §6)

- Do not commit credentials, API keys or private environment files.
- Keep `.env.example` with placeholder variable names.

## 2. Lawful and Safe Source Collection

This section merges the collection rules from ARCH §6.1, ARCH §12.2 and the Member 3 note in TEAM §2.

### 2.1. Legal and ethical rules

- Collection must respect applicable law, website terms, access restrictions, robots directives where applicable, rate limits and privacy requirements.
- Do not attempt to bypass logins, authentication, paywalls, CAPTCHAs or other access controls.
- Crawl only within an explicitly allowed scope.
- Use browser-based extraction only where permitted.
- Avoid collecting unnecessary personal or sensitive information.

### 2.2. Technical protections

- Validate user-provided URLs.
- Prevent server-side request forgery (SSRF), including access to private networks and cloud metadata endpoints.
- Restrict protocols and destination addresses.
- Apply domain-level policies and request limits.

> **Note:** the Member 3 note in the team plan does not mention robots directives, privacy and personal data, or audit logs ([IC-21](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents)). Where URL validation is enforced (at source registration, at fetch time, or both) is not specified ([DQ-03](../06-MEETINGS-AND-DECISIONS/open-questions.md#2-decisions-requiring-clarification)).

## 3. Reliability and Operations

- Queue-based background execution.
- Task timeouts and retry policies.
- Idempotent task design.
- Execution and source-level logging.
- Failure recovery.
- Database and object-storage backups.
- Monitoring of worker health and queue depth.

For the prototype, the team plan defers *production-scale monitoring infrastructure* ([Product Scope §2.2](02-product-requirements.md#22-features-to-defer-unless-required-team-10)).

## 4. Responsibility in the Team

| Concern | Owner stated in the team plan |
|---|---|
| Authentication and authorization *"at the scope required by the project"* | M1 |
| URL validation and SSRF protection; lawful collection | M3 |
| Not committing secrets | Whole team (Git rules) |
| Audit logs, backups, monitoring | **Not assigned** |
