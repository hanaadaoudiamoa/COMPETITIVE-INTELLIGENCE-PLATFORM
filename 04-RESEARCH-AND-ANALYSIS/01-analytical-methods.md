# Analytical Methods

> **Purpose:** Describe the analytical modules the platform may offer, how analyses are selected, and what the prototype's analytics work must cover.
> **Status:** Partially Defined. The candidate modules and principles are listed; indicators, algorithms and the analytical methodology are not yet defined (they are M5 deliverables).
> **Related:** [Data Contracts §4](../03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md#4-analysis-result) · [Web Sources and Data Collection](02-web-sources-and-data-collection.md) · [Roles and Responsibilities](../02-PROJECT-PLANNING/02-roles-and-responsibilities.md)

---

## 1. Candidate Analytical Modules

The analysis layer turns processed data into information relevant to the user's objectives.

| Module | Purpose | In roadmap | In MVP |
|---|---|---|---|
| Competitor Analysis | Compare companies, products, positioning and activities | Phase 4 | **Required** (competitor comparison) |
| Trend Detection | Identify changes and recurring patterns over time | Phase 4 | Candidate *"where the data supports it"* |
| Price Monitoring | Track and compare available price information | Phase 4 | Candidate *"if prices are available"* |
| SWOT Analysis | Organize strengths, weaknesses, opportunities and threats | Phase 4 | Candidate (*basic SWOT* grounded in evidence) |
| Market Analysis | Organize information about a market or industry | Phase 6 (deferred) | Deferred from MVP (`IC-02`) |
| Forecasting | Estimate possible future patterns when sufficient data exists | Phase 6 (deferred) | Deferred from MVP (`IC-02`) |
| Opportunity Detection | Identify signals that may deserve further investigation | Phase 6 (deferred) | Deferred from MVP (`IC-02`) |

The MVP requires **Competitor Comparison plus 1–2 additional modules** chosen from Trend Detection, Price Monitoring, or Basic SWOT once the demonstration dataset is finalized (`DQ-08`, `DQ-09`). The repository proposal contains `data-engine/analytics/competitors`, `trends`, `pricing`, and `swot` folders.

## 2. Objectives and Analyses

The project-creation wizard captures **objectives** (user-facing goals) separately from **`analysis.modules`** (executable analyzers) (`IC-09` resolved). Note: *innovation* (`IC-08`) is treated as a user objective or keyword theme mapped to Trend Detection / Competitor Comparison rather than a separate MVP analyzer.

## 3. Analytical Principles

- Forecasts and recommendations communicate uncertainty and evidence rather than presenting estimates as facts.
- Results retain links to the supporting records (evidence) and record their limitations.
- Analytical methods and their versions are recorded (data governance).
- Explain limitations and data coverage, and avoid presenting incomplete collection as a complete picture of the market.

## 4. Analysis Selection

The platform can support:

- Manual selection of analytical modules.
- Automatic suggestions based on project objectives and available data.
- A combination of both.

The user should remain able to review and control which analyses are executed. **No option has been chosen.**

## 5. Analytics Work in the Prototype (Member 5)

| Activity | Note |
|---|---|
| Define the questions the project should answer | Not yet done |
| Select measurable indicators | Not yet done |
| Implement competitor comparison | Required |
| Implement trend detection | Where the data supports it |
| Implement price comparison or monitoring | If prices are available |
| Develop a basic SWOT analysis | Based on collected evidence |
| Produce structured analysis results | Format: [analysis result contract](../03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md#4-analysis-result) |
| Explain limitations and data coverage | — |
| Validate analytical outputs with sample cases | — |

Deliverables: analytical methodology, competitor analysis module, one or two additional modules, indicator definitions, structured analysis output schema, validation examples and interpretation notes.

## 6. Not Yet Defined

- The analytical questions to answer.
- Indicator definitions.
- The competitor-comparison method.
- Trend-detection criteria.
- SWOT evidence rules.
- How uncertainty and limitations are represented in outputs.
