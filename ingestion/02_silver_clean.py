# Databricks notebook source
# MAGIC %md
# MAGIC # Silver Layer — Data Cleaning & Standardization
# MAGIC 
# MAGIC Cleans Bronze data: proper data types, deduplication, standardized values, null handling.
# MAGIC 
# MAGIC **Tables created:**
# MAGIC - `gov_ai.fema_silver.disaster_declarations`
# MAGIC - `gov_ai.fema_silver.public_assistance`
# MAGIC - `gov_ai.fema_silver.hazard_mitigation`

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 1: Create the Silver schema
# MAGIC Tell Genie Code: "Create a schema called gov_ai.fema_silver for cleaned FEMA data"

# COMMAND ----------

# TODO: Genie Code will generate this

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 2: Clean Disaster Declarations
# MAGIC Tell Genie Code:
# MAGIC "Create a cleaned version of gov_ai.fema_bronze.raw_disaster_declarations in gov_ai.fema_silver.disaster_declarations. Do the following:
# MAGIC - Cast all date columns (declarationDate, incidentBeginDate, incidentEndDate) to proper DATE type
# MAGIC - Remove duplicate rows based on disasterNumber + designatedArea
# MAGIC - Standardize the state column to two-letter uppercase abbreviations
# MAGIC - Replace empty strings and 'N/A' values with NULL
# MAGIC - Drop any columns that are entirely null"

# COMMAND ----------

# TODO: Genie Code will generate this

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 3: Clean Public Assistance
# MAGIC Tell Genie Code: "Create a cleaned version of gov_ai.fema_bronze.raw_public_assistance in gov_ai.fema_silver.public_assistance. Cast dates, remove duplicates, standardize state codes, handle nulls."

# COMMAND ----------

# TODO: Genie Code will generate this

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 4: Clean Hazard Mitigation
# MAGIC Tell Genie Code: "Create a cleaned version of gov_ai.fema_bronze.raw_hazard_mitigation in gov_ai.fema_silver.hazard_mitigation. Cast dates, remove duplicates, standardize state codes, handle nulls."

# COMMAND ----------

# TODO: Genie Code will generate this
