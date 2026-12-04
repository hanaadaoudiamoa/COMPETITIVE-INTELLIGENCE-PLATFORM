# Task Engineering Methodology

> **Purpose:** Define how work is decomposed, specified, isolated, verified and tracked across human developers and AI coding agents.
> **Status:** Defined (initial baseline; validate with the six team members).
> **Related:** [Task Registry](08-task-registry.md) · [Task Management and Collaboration](05-task-management-and-collaboration.md) · [Integration Strategy](04-integration-strategy.md) · [Data Contracts](../03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md)

---

## 1. Guiding Principles

1. **Context isolation:** A task receives only the context needed to complete it, with links to authoritative project documentation.
2. **Atomicity:** Work is decomposed into bounded units with independently verifiable outcomes.
3. **Explicit contracts:** Inputs, outputs, interfaces, constraints, and acceptance criteria are specified rather than assumed.
4. **Controlled dependencies:** A task depends on named deliverables, contracts, or decisions—not vaguely on another person's progress.
5. **Parallel development:** Members can work independently using agreed contracts, sample data, and mocks.
6. **Traceability:** Every task has an identifier, owner, dependencies, deliverables, and verification conditions.
7. **No invented specifications:** Unknown details are marked **Pending clarification** rather than silently filled in.
8. **Single source of truth:** Each concept has one canonical home; other documents link to it.

## 2. Work Decomposition Model

Work is organized through five levels:

| Level | Name | Meaning | Example |
|---|---|---|---|
| 1 | Project | Overall product objective | Competitive Intelligence Platform |
| 2 | Team | Collaboration group | Data Engineering |
| 3 | Module | Functional or technical area | Data Processing |
| 4 | Task | Meaningful deliverable with bounded outcome | Implement data normalization |
| 5 | Atomic subtask | Small independently verifiable unit | Implement date-field normalization |

Do not decompose work mechanically into tiny actions with no independently verifiable value. A unit is sufficiently atomic when its responsibility, inputs, outputs, and verification conditions are clear and it does not hide unrelated work.

### Example decomposition (illustrative)

**Module:** Data Processing · **Task:** Implement data normalization

1. Define and document normalization input validation.
2. Implement agreed field mapping.
3. Implement agreed date normalization rules.
4. Implement agreed text normalization rules.
5. Implement normalization error handling.
6. Write tests for specified cases.
7. Document the resulting output contract.

Exact field names, formats, and transformation rules must come from approved data contracts; they must not be invented by the task author.

## 3. Standard Task Specification

Every task uses a consistent specification. Complete known fields and mark unresolved fields as **Pending clarification**.

| Field | Required content |
|---|---|
| Task ID | Stable unique identifier (`M<member>-T<task>`) |
| Title | Specific action and expected result |
| Owner | One directly accountable member |
| Contributors | Other members who provide input or review |
| Team / Module | Organizational and technical location |
| Objective | Why the task exists |
| Context | Minimum relevant background |
| Scope | What is included |
| Out of scope | What must not be implemented |
| Context boundary | What the assignee must know and does not need to know |
| Inputs | Required data, files, decisions, or upstream deliverables |
| Input contract | Structure, types, required fields, validation, assumptions |
| Processing / Rules | Required behavior or transformation |
| Outputs | Concrete deliverables |
| Output contract | Structure, guarantees, error behavior, provenance where relevant |
| Dependencies | Exact upstream task IDs or named decisions/contracts |
| Constraints | Architectural, technical, legal, or project restrictions |
| Acceptance criteria | Observable conditions for success |
| Verification | Tests, review, demonstration, or inspection method |
| Documentation | Documentation to create or update |
| Priority | `Critical` / `High` / `Medium` / `Low`, once agreed |
| Status | `Proposed` / `Ready` / `In Progress` / `Blocked` / `In Review` / `Done` |
| Open questions | Unresolved points affecting implementation |

### Context boundary

Every task must state:
- **Must know:** Exact concepts, decisions, and documents required.
- **Does not need to know:** Unrelated project details outside its responsibility.
- **Authoritative references:** Links to canonical documents defining relevant requirements and contracts.

### Interface contract

When a task communicates with another component or member, specify:
- Producer and consumer, and purpose of the interface.
- Input and output structure (required/optional fields, data types, permitted values when defined).
- Validation rules, error/failure behavior, provenance and timestamps.
- Versioning or compatibility expectations, if defined, plus representative examples or fixtures.

Do not define exact schemas or compatibility rules without sufficient project decisions; mark them pending when necessary.

### Task Context Package (conceptual)

A task should be executable from a bounded context package without loading the entire knowledge base:

```text
task-package/
├── task-definition.md          # Objective, scope, out-of-scope, owner, status
├── context-and-references.md   # Context boundary and authoritative references
├── input-contract.md           # Inputs and validation
├── output-contract.md          # Expected outputs and guarantees
├── dependencies.md             # Upstream tasks, decisions, interface contracts
├── acceptance-tests.md         # Observable completion conditions and test cases
└── examples/                   # Representative fixtures
```

This is conceptual, not a requirement to create every file for every task. Small tasks can keep all fields in one Markdown file; split only when size or reuse makes it useful.

## 4. Definition of Ready and Definition of Done

### Definition of Ready (DoR)

A task may be marked **Ready** when:
- Its objective is understandable and its owner is identified.
- Its scope and out-of-scope boundaries are defined.
- Required inputs are identified, and input contracts are available (or an agreed mock/fixture can be used).
- Dependencies are satisfied or explicitly made non-blocking through mocks.
- Expected outputs are defined and acceptance criteria are testable.
- Relevant context and authoritative references are linked.
- Important blockers and open questions are resolved or explicitly accepted.

If a missing decision prevents safe implementation, the task remains **Proposed** or **Blocked** rather than **Ready**.

### Definition of Done (DoD)

Writing code alone does not make a task Done. A task may be marked **Done** when:
- The agreed deliverable exists and implementation follows approved scope and contracts.
- Acceptance criteria are met and relevant tests pass.
- Invalid inputs and expected failure cases are handled.
- Output conforms to the output contract and documentation is updated.
- Integration obligations are fulfilled or explicitly handed off, and work has been reviewed according to the team's agreed process.
