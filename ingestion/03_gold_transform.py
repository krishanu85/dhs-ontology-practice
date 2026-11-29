# Databricks notebook source
# MAGIC %md
# MAGIC # Gold Layer — Business-Ready Transformations
# MAGIC 
# MAGIC Adds business logic: fiscal year, incident categories, joins between tables.
# MAGIC These are the tables that Genie Agents, dashboards, and apps use.
# MAGIC 
# MAGIC **Prerequisite:** Run `01_bronze_ingest.py` and `02_silver_clean.py` first.
# MAGIC 
# MAGIC **Tables created:**
# MAGIC - `gov_ai.fema_gold.disaster_declarations`
# MAGIC - `gov_ai.fema_gold.public_assistance_projects`
# MAGIC - `gov_ai.fema_gold.hazard_mitigation`
# MAGIC 
# MAGIC **How to run:** Attach serverless compute, then click **Run All**.

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 1: Create the Gold schema

# COMMAND ----------

spark.sql("CREATE SCHEMA IF NOT EXISTS gov_ai.fema_gold COMMENT 'Business-ready FEMA data for Genie One ontology'")
print("✅ Schema gov_ai.fema_gold created (or already exists)")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 2: Build Gold Disaster Declarations
# MAGIC 
# MAGIC Adds:
# MAGIC - **fiscal_year**: Federal fiscal year (Oct 1 start)
# MAGIC - **days_to_declaration**: Days between incident start and declaration
# MAGIC - **incident_category**: Broader grouping of incident types (Storm, Flood, Fire, Other)

# COMMAND ----------

from pyspark.sql import functions as F

print("⏳ Building gold disaster declarations...")

df = spark.table("gov_ai.fema_silver.disaster_declarations")

# Add fiscal year (Federal FY starts Oct 1)
df = df.withColumn(
    "fiscal_year",
    F.when(F.month("declarationDate") >= 10, F.year("declarationDate") + 1)
     .otherwise(F.year("declarationDate"))
)

# Add days to declaration
df = df.withColumn(
    "days_to_declaration",
    F.datediff(F.col("declarationDate"), F.col("incidentBeginDate"))
)

# Add incident category (broader grouping)
df = df.withColumn(
    "incident_category",
    F.when(
        F.col("incidentType").isin("Hurricane", "Typhoon", "Tropical Storm", "Severe Storm(s)", "Severe Storm"),
        "Storm"
    ).when(
        F.col("incidentType").isin("Flood", "Coastal Storm"),
        "Flood"
    ).when(
        F.col("incidentType").isin("Fire", "Wildfire"),
        "Fire"
    ).otherwise("Other")
)

# Save
df.write.mode("overwrite").saveAsTable("gov_ai.fema_gold.disaster_declarations")

count = spark.sql("SELECT COUNT(*) as cnt FROM gov_ai.fema_gold.disaster_declarations").collect()[0]["cnt"]
print(f"✅ gov_ai.fema_gold.disaster_declarations — {count:,} rows")

# Quick preview of the new columns
display(
    spark.sql("""
        SELECT fiscal_year, incident_category, COUNT(*) as declarations
        FROM gov_ai.fema_gold.disaster_declarations
        GROUP BY fiscal_year, incident_category
        ORDER BY fiscal_year DESC, declarations DESC
        LIMIT 20
    """)
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 3: Build Gold Public Assistance Projects
# MAGIC 
# MAGIC Adds fiscal_year and joins with disaster declarations to bring in
# MAGIC state, incidentType, and incident_category.

# COMMAND ----------

print("⏳ Building gold public assistance projects...")

pa = spark.table("gov_ai.fema_silver.public_assistance")
dd = spark.table("gov_ai.fema_gold.disaster_declarations").select(
    "disasterNumber", "state", "incidentType", "incident_category", "fiscal_year"
).dropDuplicates(["disasterNumber"])

# Join public assistance with disaster declarations on disasterNumber
df = pa.join(dd, on="disasterNumber", how="left")

df.write.mode("overwrite").saveAsTable("gov_ai.fema_gold.public_assistance_projects")

count = spark.sql("SELECT COUNT(*) as cnt FROM gov_ai.fema_gold.public_assistance_projects").collect()[0]["cnt"]
print(f"✅ gov_ai.fema_gold.public_assistance_projects — {count:,} rows")

# Quick preview of funding by state
display(
    spark.sql("""
        SELECT state, incident_category,
               SUM(federalShareObligated) as total_obligated,
               COUNT(*) as project_count
        FROM gov_ai.fema_gold.public_assistance_projects
        WHERE state IS NOT NULL
        GROUP BY state, incident_category
        ORDER BY total_obligated DESC
        LIMIT 20
    """)
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 4: Build Gold Hazard Mitigation
# MAGIC 
# MAGIC Adds fiscal_year based on the date approved.

# COMMAND ----------

print("⏳ Building gold hazard mitigation...")

df = spark.table("gov_ai.fema_silver.hazard_mitigation")

# Find the best date column for fiscal year calculation
date_cols = [c for c in df.columns if "date" in c.lower()]
print(f"  Available date columns: {date_cols}")

# Use dateApproved if it exists, otherwise try the first available date column
fy_col = "dateApproved" if "dateApproved" in df.columns else (date_cols[0] if date_cols else None)

if fy_col:
    df = df.withColumn(
        "fiscal_year",
        F.when(F.month(fy_col) >= 10, F.year(fy_col) + 1)
         .otherwise(F.year(fy_col))
    )
    print(f"  Using '{fy_col}' for fiscal year calculation")
else:
    print("  ⚠️ No date column found for fiscal year — skipping")

df.write.mode("overwrite").saveAsTable("gov_ai.fema_gold.hazard_mitigation")

count = spark.sql("SELECT COUNT(*) as cnt FROM gov_ai.fema_gold.hazard_mitigation").collect()[0]["cnt"]
print(f"✅ gov_ai.fema_gold.hazard_mitigation — {count:,} rows")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Summary — All Gold Tables Ready

# COMMAND ----------

print("=" * 60)
print("GOLD LAYER COMPLETE — Ready for Genie One Ontology")
print("=" * 60)
print()

for table in ["disaster_declarations", "public_assistance_projects", "hazard_mitigation"]:
    count = spark.sql(f"SELECT COUNT(*) as cnt FROM gov_ai.fema_gold.{table}").collect()[0]["cnt"]
    cols = len(spark.table(f"gov_ai.fema_gold.{table}").columns)
    print(f"  gov_ai.fema_gold.{table}")
    print(f"    → {count:,} rows, {cols} columns")
    print()

print("🎉 All done! Your data is ready for:")
print("  1. AI metadata generation (Catalog Explorer)")
print("  2. Metric view creation (SQL Editor)")
print("  3. Genie Agent creation (Genie Agents page)")
print("  4. Dashboard building (Dashboards)")
print("  5. App building (Genie App Builder)")
