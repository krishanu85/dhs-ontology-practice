# Databricks notebook source
# MAGIC %md
# MAGIC # Gold Layer — Business-Ready Transformations
# MAGIC 
# MAGIC Adds business logic: fiscal year, incident categories, joins between tables.
# MAGIC These are the tables that Genie Agents, dashboards, and apps use.
# MAGIC 
# MAGIC **Tables created:**
# MAGIC - `gov_ai.fema_gold.disaster_declarations`
# MAGIC - `gov_ai.fema_gold.public_assistance_projects`
# MAGIC - `gov_ai.fema_gold.hazard_mitigation`

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 1: Create the Gold schema
# MAGIC Tell Genie Code: "Create a schema called gov_ai.fema_gold for business-ready FEMA data"

# COMMAND ----------

# TODO: Genie Code will generate this

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 2: Build Gold Disaster Declarations
# MAGIC Tell Genie Code:
# MAGIC "Create a gold table gov_ai.fema_gold.disaster_declarations from the silver table. Add these calculated columns:
# MAGIC - fiscal_year: Federal fiscal year (if month >= 10, year + 1, else year)
# MAGIC - days_to_declaration: Days between incidentBeginDate and declarationDate
# MAGIC - incident_category: Group incidentType into broader categories:
# MAGIC   'Storm' (Hurricane, Typhoon, Tropical Storm, Severe Storm(s)),
# MAGIC   'Flood', 'Fire' (Fire, Wildfire), 'Other' (everything else)
# MAGIC Filter out any rows where declarationType = 'DR' AND lastRefresh is null (withdrawn declarations)."

# COMMAND ----------

# TODO: Genie Code will generate this

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 3: Build Gold Public Assistance Projects
# MAGIC Tell Genie Code:
# MAGIC "Create a gold table gov_ai.fema_gold.public_assistance_projects from the silver table.
# MAGIC Add fiscal_year. Join with gov_ai.fema_gold.disaster_declarations on disasterNumber
# MAGIC to bring in state, incidentType, and incident_category."

# COMMAND ----------

# TODO: Genie Code will generate this

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 4: Build Gold Hazard Mitigation
# MAGIC Tell Genie Code: "Create a gold table gov_ai.fema_gold.hazard_mitigation from the silver table. Add fiscal_year."

# COMMAND ----------

# TODO: Genie Code will generate this
