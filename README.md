# DHS Ontology Practice — FEMA Disaster Response

## Overview

This project builds a Genie One ontology for FEMA disaster response data, following the DHS Deployment Strategist workflow playbook.

**Data Source:** OpenFEMA public API (`https://www.fema.gov/api/open/v2/`)

**Target Catalog:** `gov_ai` in Databricks

## Architecture

```
OpenFEMA API → Bronze (raw) → Silver (cleaned) → Gold (business-ready) → Ontology → Genie One
```

### Data Layers

| Layer | Schema | Purpose |
|---|---|---|
| Bronze | `gov_ai.fema_bronze` | Raw API data, no transformations. Audit trail. |
| Silver | `gov_ai.fema_silver` | Cleaned: proper types, deduped, standardized. |
| Gold | `gov_ai.fema_gold` | Business-ready: fiscal year, categories, joins. |

### Datasets

| Dataset | API Endpoint | Description |
|---|---|---|
| Disaster Declarations | `DisasterDeclarationsSummaries` | Presidential disaster/emergency declarations |
| Public Assistance | `PublicAssistanceFundedProjectsDetails` | FEMA-funded recovery projects and obligations |
| Hazard Mitigation | `HazardMitigationAssistanceProjects` | BRIC, FMA mitigation awards |

## Project Structure

```
ingestion/          ← Notebooks for Bronze → Silver → Gold pipeline
ontology/           ← Metric views, agent configs, Page definitions
bundles/            ← Declarative Automation Bundle for CI/CD
```

## Key Business Concepts

- **Fiscal Year:** Federal FY starts October 1. FY2024 = Oct 1 2023 – Sep 30 2024.
- **Obligated Amount:** Total federal dollars committed (`federalShareObligated`).
- **Incident Category:** Storms (Hurricane, Typhoon, Tropical Storm, Severe Storm(s)), Flood, Fire (Fire, Wildfire), Other.
