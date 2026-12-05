# Security, Reliability and Compliance

> **Purpose:** Gather in one place every security, safe-collection, reliability and compliance requirement for the platform.
> **Status:** Defined as principles. Concrete values (rate limits, retry limits, timeouts, retention periods) and enforcement points are not defined.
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

### Secrets in the repository

- Do not commit credentials, API keys or private environment files.
- Keep `.env.example` with placeholder variable names.

## 2. Lawful and Safe Source Collection

These rules combine the platform's safe-collection principles and Member 3's data-collection responsibilities.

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

> **Note (`2026-12-05`):** Member 3's collection responsibilities explicitly include robots directives, rate limits, avoiding unnecessary personal data, and audit/collection logging (`IC-21` resolved). URL validation and SSRF protection are enforced **both** at source registration (FastAPI) **and** immediately before fetch time (Python worker) via a shared validator (`DQ-03` resolved).

## 3. Reliability and Operations

- Queue-based background execution.
- Task timeouts and retry policies.
- Idempotent task design.
- Execution and source-level logging.
- Failure recovery.
- Database and object-storage backups.
- Monitoring of worker health and queue depth.

For the prototype, the MVP plan defers *production-scale monitoring infrastructure* ([Product Scope §2.2](02-product-requirements.md#22-features-to-defer-unless-required)).

## 4. Responsibility in the Team

| Concern | Owner stated in the team plan |
|---|---|
| Authentication and authorization *"at the scope required by the project"* | M1 |
| URL validation and SSRF protection; lawful collection | M3 |
| Not committing secrets | Whole team (Git rules) |
| Audit logs, backups, monitoring | **Not assigned** |
