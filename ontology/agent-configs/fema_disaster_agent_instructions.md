# FEMA Disaster Response Agent — Configuration Notes

## Agent Name
FEMA Disaster Response Assistant

## Tables
- `gov_ai.fema_gold.disaster_declarations`
- `gov_ai.fema_gold.public_assistance_projects`
- `gov_ai.fema_gold.hazard_mitigation`
- `gov_ai.fema_gold.disaster_response_metrics` (metric view)

## Text Instructions
1. DHS fiscal year runs October 1 through September 30. FY2024 = Oct 1 2023 – Sep 30 2024.
2. When users say 'funding' or 'spend,' they mean federalShareObligated unless they specify otherwise.
3. When users ask about 'storms,' include incidentType values: Hurricane, Typhoon, Tropical Storm, Severe Storm(s).
4. Default to the most recent complete fiscal year when users don't specify a time period.
5. Always include state in results when showing funding data, unless the user asks for a national total.

## SQL Expressions
- `total_obligated = SUM(federalShareObligated)`
- `declaration_count = COUNT(DISTINCT disasterNumber)`
- `fiscal_year = CASE WHEN MONTH(declarationDate) >= 10 THEN YEAR(declarationDate) + 1 ELSE YEAR(declarationDate) END`

## Example Questions (for benchmark testing)
1. How many disaster declarations were there in FY2024?
2. What are the top 10 states by total obligated public assistance funding?
3. Show me all hurricane declarations in the last 5 years.
4. What's the average project cost for debris removal?
5. Compare disaster declarations by incident type year over year.
6. How much has FEMA obligated for flood disasters in Texas?
7. What's the trend in disaster declarations over the last 10 years?
