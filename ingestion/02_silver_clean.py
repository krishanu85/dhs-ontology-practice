# Databricks notebook source
# MAGIC %md
# MAGIC # Silver Layer — Data Cleaning & Standardization
# MAGIC 
# MAGIC Cleans Bronze data: proper data types, deduplication, standardized values, null handling.
# MAGIC 
# MAGIC **Prerequisite:** Run `01_bronze_ingest.py` first.
# MAGIC 
# MAGIC **Tables created:**
# MAGIC - `gov_ai.fema_silver.disaster_declarations`
# MAGIC - `gov_ai.fema_silver.public_assistance`
# MAGIC - `gov_ai.fema_silver.hazard_mitigation`
# MAGIC 
# MAGIC **How to run:** Attach serverless compute, then click **Run All**.

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 1: Create the Silver schema

# COMMAND ----------

spark.sql("CREATE SCHEMA IF NOT EXISTS gov_ai.fema_silver COMMENT 'Cleaned and standardized FEMA data'")
print("✅ Schema gov_ai.fema_silver created (or already exists)")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 2: Clean Disaster Declarations
# MAGIC 
# MAGIC - Cast date columns to proper DATE type
# MAGIC - Deduplicate on disasterNumber + designatedArea
# MAGIC - Standardize state to uppercase two-letter codes
# MAGIC - Replace empty strings and 'N/A' with NULL

# COMMAND ----------

from pyspark.sql import functions as F
from pyspark.sql.types import DateType

print("⏳ Cleaning disaster declarations...")

df = spark.table("gov_ai.fema_bronze.raw_disaster_declarations")

# Cast date columns
date_cols = [c for c in df.columns if "date" in c.lower() or "Date" in c]
for col_name in date_cols:
    df = df.withColumn(col_name, F.to_date(F.col(col_name)))

# Replace empty strings and 'N/A' with NULL
for col_name in df.columns:
    if df.schema[col_name].dataType.simpleString() == "string":
        df = df.withColumn(
            col_name,
            F.when(
                (F.col(col_name) == "") | (F.col(col_name) == "N/A") | (F.col(col_name) == "null"),
                F.lit(None)
            ).otherwise(F.col(col_name))
        )

# Standardize state to uppercase
if "state" in df.columns:
    df = df.withColumn("state", F.upper(F.trim(F.col("state"))))

# Deduplicate
df = df.dropDuplicates(["disasterNumber", "designatedArea"])

# Save
df.write.mode("overwrite").saveAsTable("gov_ai.fema_silver.disaster_declarations")

count = spark.sql("SELECT COUNT(*) as cnt FROM gov_ai.fema_silver.disaster_declarations").collect()[0]["cnt"]
print(f"✅ gov_ai.fema_silver.disaster_declarations — {count:,} rows")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 3: Clean Public Assistance Projects

# COMMAND ----------

print("⏳ Cleaning public assistance projects...")

df = spark.table("gov_ai.fema_bronze.raw_public_assistance")

# Cast date columns
date_cols = [c for c in df.columns if "date" in c.lower() or "Date" in c]
for col_name in date_cols:
    df = df.withColumn(col_name, F.to_date(F.col(col_name)))

# Replace empty strings and 'N/A' with NULL
for col_name in df.columns:
    if df.schema[col_name].dataType.simpleString() == "string":
        df = df.withColumn(
            col_name,
            F.when(
                (F.col(col_name) == "") | (F.col(col_name) == "N/A") | (F.col(col_name) == "null"),
                F.lit(None)
            ).otherwise(F.col(col_name))
        )

# Standardize state to uppercase
if "state" in df.columns:
    df = df.withColumn("state", F.upper(F.trim(F.col("state"))))

# Save
df.write.mode("overwrite").saveAsTable("gov_ai.fema_silver.public_assistance")

count = spark.sql("SELECT COUNT(*) as cnt FROM gov_ai.fema_silver.public_assistance").collect()[0]["cnt"]
print(f"✅ gov_ai.fema_silver.public_assistance — {count:,} rows")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 4: Clean Hazard Mitigation Projects

# COMMAND ----------

print("⏳ Cleaning hazard mitigation projects...")

df = spark.table("gov_ai.fema_bronze.raw_hazard_mitigation")

# Cast date columns
date_cols = [c for c in df.columns if "date" in c.lower() or "Date" in c]
for col_name in date_cols:
    df = df.withColumn(col_name, F.to_date(F.col(col_name)))

# Replace empty strings and 'N/A' with NULL
for col_name in df.columns:
    if df.schema[col_name].dataType.simpleString() == "string":
        df = df.withColumn(
            col_name,
            F.when(
                (F.col(col_name) == "") | (F.col(col_name) == "N/A") | (F.col(col_name) == "null"),
                F.lit(None)
            ).otherwise(F.col(col_name))
        )

# Standardize state to uppercase
if "state" in df.columns:
    df = df.withColumn("state", F.upper(F.trim(F.col("state"))))

# Save
df.write.mode("overwrite").saveAsTable("gov_ai.fema_silver.hazard_mitigation")

count = spark.sql("SELECT COUNT(*) as cnt FROM gov_ai.fema_silver.hazard_mitigation").collect()[0]["cnt"]
print(f"✅ gov_ai.fema_silver.hazard_mitigation — {count:,} rows")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Summary

# COMMAND ----------

print("Silver layer summary:")
for table in ["disaster_declarations", "public_assistance", "hazard_mitigation"]:
    count = spark.sql(f"SELECT COUNT(*) as cnt FROM gov_ai.fema_silver.{table}").collect()[0]["cnt"]
    print(f"  gov_ai.fema_silver.{table}: {count:,} rows")

print("\n🎉 Silver cleaning complete! Next step: run 03_gold_transform.py")
