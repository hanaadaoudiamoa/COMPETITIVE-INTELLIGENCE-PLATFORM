# Task Management and Collaboration

> **Purpose:** Describe how the team meets, tracks tasks and coordinates day to day.
> **Status:** Defined (suggested routine).
> **Related:** [Roles and Responsibilities §4](02-roles-and-responsibilities.md#4-shared-responsibilities) · [Integration Strategy §4 (Definition of Done)](04-integration-strategy.md#4-definition-of-done) · [Task Engineering Methodology](07-task-engineering-methodology.md) · [Task Registry](08-task-registry.md) · [Repository and Git Workflow](06-repository-and-git-workflow.md) · [Decision Log](../06-MEETINGS-AND-DECISIONS/decision-log.md)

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

### Task statuses, priorities and IDs

- **Statuses:** `Proposed` (identified, not yet specified) → `Ready` (meets Definition of Ready) → `In Progress` → `Blocked` (unresolved dependency or decision) → `In Review` → `Done` (meets Definition of Done).
- **Priorities:** `Critical`, `High`, `Medium`, `Low` (assigned by project goals and schedule, not task ID).
- **Stable ID convention:** `M<member-number>-T<task-number>` for tasks, and `M<member-number>-T<task-number>-ST<subtask-number>` for atomic subtasks (e.g., `M4-T03-ST02`). Keep IDs stable when titles or file locations change.

## 3. Planning and Execution Workflow

1. Confirm product scope and architecture boundaries.
2. Identify modules and assign module ownership.
3. Decompose modules into candidate tasks ([Task Registry](08-task-registry.md)).
4. Decompose tasks into atomic subtasks where useful ([Task Engineering Methodology](07-task-engineering-methodology.md)).
5. Specify context, scope, inputs, outputs, contracts, dependencies, constraints, and acceptance criteria.
6. Identify shared interfaces and agree on contracts.
7. Prepare sample data, fixtures, or mocks for parallel work.
8. Review tasks against the Definition of Ready.
9. Prioritize and schedule tasks (using the actual course deadline and team availability; do not invent dates).
10. Execute tasks independently within their boundaries.
11. Verify outputs against acceptance criteria.
12. Integrate producer and consumer components.
13. Update task status and documentation.
14. Revisit decomposition as technical knowledge grows.

## 4. Guiding Recommendation

Agree on the project scope, data contracts and API contracts **before parallel development**. Integrate continuously, and make the end-to-end prototype the team's shared objective.

Decisions and open questions raised in meetings are recorded in [06-MEETINGS-AND-DECISIONS](../06-MEETINGS-AND-DECISIONS/decision-log.md).

**Not yet defined:** which Kanban tool is used, who facilitates meetings, and how disagreements are decided.
