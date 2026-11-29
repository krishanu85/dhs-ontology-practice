# Databricks notebook source
# MAGIC %md
# MAGIC # Bronze Layer — Raw Data Ingestion
# MAGIC 
# MAGIC Pulls raw data from the OpenFEMA API and loads it as-is into Bronze tables.
# MAGIC No transformations — this is the audit trail.
# MAGIC 
# MAGIC **Tables created:**
# MAGIC - `gov_ai.fema_bronze.raw_disaster_declarations`
# MAGIC - `gov_ai.fema_bronze.raw_public_assistance`
# MAGIC - `gov_ai.fema_bronze.raw_hazard_mitigation`

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 1: Create the Bronze schema
# MAGIC Tell Genie Code: "Create a schema called gov_ai.fema_bronze for raw FEMA data"

# COMMAND ----------

# TODO: Genie Code will generate this
# spark.sql("CREATE SCHEMA IF NOT EXISTS gov_ai.fema_bronze")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 2: Ingest Disaster Declarations
# MAGIC Tell Genie Code: "Pull data from https://www.fema.gov/api/open/v2/DisasterDeclarationsSummaries?$format=csv and load it as-is into gov_ai.fema_bronze.raw_disaster_declarations"

# COMMAND ----------

# TODO: Genie Code will generate this

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 3: Ingest Public Assistance Projects
# MAGIC Tell Genie Code: "Pull data from https://www.fema.gov/api/open/v2/PublicAssistanceFundedProjectsDetails?$format=csv and load it into gov_ai.fema_bronze.raw_public_assistance"

# COMMAND ----------

# TODO: Genie Code will generate this

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 4: Ingest Hazard Mitigation
# MAGIC Tell Genie Code: "Pull data from https://www.fema.gov/api/open/v2/HazardMitigationAssistanceProjects?$format=csv and load it into gov_ai.fema_bronze.raw_hazard_mitigation"

# COMMAND ----------

# TODO: Genie Code will generate this
