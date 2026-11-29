# Page: Obligated Amount

**Domain:** FEMA Disaster Response

## Definition

The Obligated Amount represents the total federal dollars committed to approved disaster recovery and mitigation projects. It is the primary funding metric used across FEMA disaster response reporting.

## Calculation
```sql
SUM(federalShareObligated)
```

## Usage Notes
- When users say 'funding,' 'spend,' or 'cost,' they typically mean the obligated amount unless they specify otherwise.
- Obligated amount represents committed funds, not necessarily disbursed funds.
- Always specify the scope (state, fiscal year, incident type) when reporting obligated amounts.

## Related Assets
- Metric View: disaster_response_metrics
- Genie Agent: FEMA Disaster Response Assistant
