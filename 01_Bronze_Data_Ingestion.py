# Databricks notebook source
# Bronze Layer - AWS S3 Data Ingestion

from pyspark.sql.functions import to_date, col

# AWS S3 source location
s3_path = "s3://automotive-manufacturing-data-ykavuri-2026/raw/00_Generate_Manufacturing_Data.csv"

# Read raw manufacturing data from AWS S3
s3_df = (
    spark.read
    .option("header", "true")
    .option("inferSchema", "true")
    .csv(s3_path)
)

print("Total records from AWS S3:", s3_df.count())

# Ensure the production date has the correct data type
s3_df = s3_df.withColumn(
    "production_date",
    to_date(col("production_date"))
)

# Write data into Bronze Delta table
(
    s3_df.write
    .format("delta")
    .mode("overwrite")
    .option("overwriteSchema", "true")
    .saveAsTable("bronze_manufacturing")
)

# Verify Bronze table
bronze_df = spark.table("bronze_manufacturing")

print("Bronze records:", bronze_df.count())
bronze_df.printSchema()

display(bronze_df.limit(10))
