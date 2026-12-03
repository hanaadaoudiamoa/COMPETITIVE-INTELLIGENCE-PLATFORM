# Task Management and Collaboration

> **Purpose:** Describe how the team meets, tracks tasks and coordinates day to day.
> **Status:** Defined (suggested routine).
> **Sources:** [TEAM](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_team_work_distribution.md) §9, §12
> **Related:** [Roles and Responsibilities §4](02-roles-and-responsibilities.md#4-shared-responsibilities) · [Integration Strategy §4 (Definition of Done)](04-integration-strategy.md#4-definition-of-done) · [Repository and Git Workflow](06-repository-and-git-workflow.md) · [Decision Log](../06-MEETINGS-AND-DECISIONS/decision-log.md)

---

## 1. Meeting Routine

| Meeting | Frequency | Purpose |
|---|---|---|
| Team sync | 2–3 times per week | Progress, blockers and dependencies |
| Technical integration | Weekly | Test communication between modules |
| Planning | At the start of each week | Assign tasks and agree on deliverables |
| Final review | Before each milestone | Verify acceptance criteria and demo readiness |

### Team sync questions

1. What did I complete?
2. What am I working on next?
3. What is blocking me?
4. Do I need an interface or decision from another member?

## 2. Task Tracking

Use a shared Kanban board with these columns:

```mermaid
flowchart LR
    BACKLOG["Backlog"] --> TODO["To Do"] --> PROGRESS["In Progress"] --> REVIEW["In Review"] --> TESTING["Testing"] --> DONE["Done"]
```

Each task should have:

- One accountable owner.
- A clear expected output.
- Acceptance criteria.
- Dependencies, if any.
- A target date.

A task moves to **Done** only when it meets the [Definition of Done](04-integration-strategy.md#4-definition-of-done).

## 3. Guiding Recommendation

Agree on the project scope, data contracts and API contracts **before parallel development**. Integrate continuously, and make the end-to-end prototype the team's shared objective.

Decisions and open questions raised in meetings are recorded in [06-MEETINGS-AND-DECISIONS](../06-MEETINGS-AND-DECISIONS/decision-log.md).

**Not yet defined:** which Kanban tool is used, who facilitates meetings, and how disagreements are decided.
