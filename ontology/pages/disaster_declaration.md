# Page: Disaster Declaration

**Domain:** FEMA Disaster Response
**Subdomain:** Disaster Declarations

## Definition

A Disaster Declaration is a formal determination by the President that a disaster or emergency exists, triggering federal assistance under the Robert T. Stafford Disaster Relief and Emergency Assistance Act.

## Types
- **Major Disaster Declaration (DR):** For natural catastrophes that cause damage of sufficient severity and magnitude to warrant major disaster assistance.
- **Emergency Declaration (EM):** For any occasion or instance where the President determines federal assistance is needed to supplement state and local efforts.
- **Fire Management Assistance Declaration (FM):** For fires threatening such destruction as would constitute a major disaster.

## Key Fields
- `disasterNumber` — Unique identifier for each disaster
- `declarationDate` — Date the declaration was issued
- `incidentType` — Type of incident (Hurricane, Flood, Fire, etc.)
- `state` — Two-letter state abbreviation
- `designatedArea` — County or tribal area designated for assistance

## Related Assets
- Dashboard: FEMA Disaster Trends
- Genie Agent: FEMA Disaster Response Assistant
- Metric View: disaster_response_metrics
