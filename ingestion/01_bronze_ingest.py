# Databricks notebook source
# MAGIC %md
# MAGIC # Bronze Layer — Raw Data Ingestion
# MAGIC 
# MAGIC This notebook pulls raw data from the OpenFEMA API and loads it as-is into Bronze tables.
# MAGIC No transformations — this is the audit trail.
# MAGIC 
# MAGIC **Tables created:**
# MAGIC - `gov_ai.fema_bronze.raw_disaster_declarations`
# MAGIC - `gov_ai.fema_bronze.raw_public_assistance`
# MAGIC - `gov_ai.fema_bronze.raw_hazard_mitigation`
# MAGIC 
# MAGIC **How to run:** Attach serverless compute (or any cluster), then click **Run All**.

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 1: Create the Bronze schema

# COMMAND ----------

spark.sql("CREATE SCHEMA IF NOT EXISTS gov_ai.fema_bronze COMMENT 'Raw FEMA data from OpenFEMA API — no transformations'")
print("✅ Schema gov_ai.fema_bronze created (or already exists)")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 2: Ingest Disaster Declarations
# MAGIC 
# MAGIC Source: `https://www.fema.gov/api/open/v2/DisasterDeclarationsSummaries`
# MAGIC 
# MAGIC This dataset contains every presidential disaster and emergency declaration.

# COMMAND ----------

import pandas as pd

print("⏳ Pulling Disaster Declarations from OpenFEMA API... (this may take a minute)")

url = "https://www.fema.gov/api/open/v2/DisasterDeclarationsSummaries?$format=csv"
pdf = pd.read_csv(url)

print(f"📥 Downloaded {len(pdf):,} rows, {len(pdf.columns)} columns")

# Convert to Spark DataFrame and save as a Delta table
df = spark.createDataFrame(pdf)
df.write.mode("overwrite").saveAsTable("gov_ai.fema_bronze.raw_disaster_declarations")

row_count = spark.sql("SELECT COUNT(*) as cnt FROM gov_ai.fema_bronze.raw_disaster_declarations").collect()[0]["cnt"]
print(f"✅ gov_ai.fema_bronze.raw_disaster_declarations — {row_count:,} rows saved")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 3: Ingest Public Assistance Funded Projects
# MAGIC 
# MAGIC Source: `https://www.fema.gov/api/open/v2/PublicAssistanceFundedProjectsDetails`
# MAGIC 
# MAGIC This dataset contains FEMA-funded recovery projects and their obligated amounts.
# MAGIC 
# MAGIC ⚠️ **This is a large dataset** — it may take several minutes to download.

# COMMAND ----------

print("⏳ Pulling Public Assistance Projects from OpenFEMA API... (this is a large dataset, may take 3-5 minutes)")

url = "https://www.fema.gov/api/open/v2/PublicAssistanceFundedProjectsDetails?$format=csv"
pdf = pd.read_csv(url, low_memory=False)

print(f"📥 Downloaded {len(pdf):,} rows, {len(pdf.columns)} columns")

df = spark.createDataFrame(pdf)
df.write.mode("overwrite").saveAsTable("gov_ai.fema_bronze.raw_public_assistance")

row_count = spark.sql("SELECT COUNT(*) as cnt FROM gov_ai.fema_bronze.raw_public_assistance").collect()[0]["cnt"]
print(f"✅ gov_ai.fema_bronze.raw_public_assistance — {row_count:,} rows saved")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 4: Ingest Hazard Mitigation Assistance Projects
# MAGIC 
# MAGIC Source: `https://www.fema.gov/api/open/v4/HazardMitigationAssistanceProjects`
# MAGIC 
# MAGIC This dataset contains BRIC, FMA, and related mitigation awards.
# MAGIC Note: This dataset uses API **v4** (v2 was retired).

# COMMAND ----------

print("⏳ Pulling Hazard Mitigation Projects from OpenFEMA API (v4)...")

url = "https://www.fema.gov/api/open/v4/HazardMitigationAssistanceProjects?$format=csv"
pdf = pd.read_csv(url, low_memory=False)

print(f"📥 Downloaded {len(pdf):,} rows, {len(pdf.columns)} columns")

df = spark.createDataFrame(pdf)
df.write.mode("overwrite").saveAsTable("gov_ai.fema_bronze.raw_hazard_mitigation")

row_count = spark.sql("SELECT COUNT(*) as cnt FROM gov_ai.fema_bronze.raw_hazard_mitigation").collect()[0]["cnt"]
print(f"✅ gov_ai.fema_bronze.raw_hazard_mitigation — {row_count:,} rows saved")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Summary
# MAGIC 
# MAGIC All three Bronze tables have been loaded. Run the cells below to verify.

# COMMAND ----------

# Show what we've got
for table in ["raw_disaster_declarations", "raw_public_assistance", "raw_hazard_mitigation"]:
    count = spark.sql(f"SELECT COUNT(*) as cnt FROM gov_ai.fema_bronze.{table}").collect()[0]["cnt"]
    print(f"  gov_ai.fema_bronze.{table}: {count:,} rows")

print("\n🎉 Bronze ingestion complete! Next step: run 02_silver_clean.py")
