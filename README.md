🚗 Automotive Manufacturing Data Engineering Pipeline

End-to-End Data Engineering Project | AWS S3 | Databricks | PySpark | Delta Lake | Spark SQL

📌 Project Overview

This project demonstrates an end-to-end cloud data engineering pipeline for analyzing automotive manufacturing production and quality data.

The solution integrates Amazon S3 with Databricks to ingest raw manufacturing data, transform it using PySpark and Delta Lake, and generate business insights through interactive dashboards.

The project processes 10,000 synthetically generated manufacturing records representing four manufacturing plants and five vehicle models.

Disclaimer: This is an independent portfolio project using synthetic data. It is not affiliated with Toyota or any automotive manufacturer.

🏗️ Data Architecture

The pipeline follows the Medallion Architecture (Bronze, Silver, Gold).

Synthetic Manufacturing Data (Python)
                 |
                 v
       CSV File Generation
                 |
                 v
        Amazon S3 (Raw Data)
                 |
                 v
     Databricks Unity Catalog
       (External Location)
                 |
                 v
      PySpark Data Ingestion
                 |
                 v
       Bronze Layer (Delta)
                 |
                 v
       Silver Layer (Delta)
                 |
                 v
        Gold Layer (Delta)
                 |
                 v
          Spark SQL
                 |
                 v
    Databricks Analytics Dashboard

☁️ AWS S3 — Cloud Data Storage

Amazon S3 serves as the cloud storage layer for raw manufacturing data.

Implementation:

* Created a private S3 bucket in the AWS us-east-1 region.
* Uploaded a CSV dataset containing 10,000 synthetic manufacturing records.
* Organized the source data under the raw/ prefix.
* Enabled S3 Block Public Access.
* Used server-side encryption (SSE-S3).

🔐 Databricks Unity Catalog Integration

Configured a Unity Catalog external location to securely access the S3 bucket.

External location: automotive_manufacturing_raw

Configuration:

* AWS IAM role-based authentication.
* Read-only access to the external storage location.
* Successful connection validation.
* No hardcoded AWS access keys.

🥉 Bronze Layer — Raw Data Ingestion

* Reads the manufacturing CSV dataset directly from Amazon S3 using PySpark.
* Preserves the ingested manufacturing records.
* Stores the data in the bronze_manufacturing Delta table.
* Successfully ingested 10,000 records.

🥈 Silver Layer — Data Cleaning

* Reads data from the Bronze Delta table.
* Removes duplicate production records.
* Checks for missing values.
* Validates manufacturing production and defect counts.
* Stores cleaned records in the silver_manufacturing Delta table.

Result: 10,000 valid records.

🥇 Gold Layer — Business Analytics

Transforms cleaned manufacturing data into analytical datasets.

Aggregations include:

* Overall manufacturing production KPIs.
* Total vehicle production by model.
* Manufacturing quality and defect rates by plant.
* Monthly production trends.

The Gold tables support Spark SQL analysis and dashboard visualizations.

🛠️ Technologies Used

Technology	Purpose
Amazon S3	Cloud storage for raw manufacturing data
AWS IAM	Secure role-based access
Databricks	Data engineering and analytics platform
Unity Catalog	External storage access and governance
PySpark	Distributed data processing
Delta Lake	Bronze, Silver, and Gold data storage
Spark SQL	Analytical queries and aggregations
Python	Synthetic manufacturing data generation
GitHub	Version control and project documentation

📂 Project Structure

automotive-manufacturing-data-engineering/
│
├── 00_Generate_Manufacturing_Data.py
├── 01_Bronze_Data_Ingestion.py
├── 02_Silver_Data_Cleaning..py
├── 03_Gold_Manufacturing_Analytics.py
├── 04_Spark_SQL_Analytics.py
├── manufacturing_dashboard.png
├── README.md
└── .gitignore

📊 Manufacturing Analytics Dashboard

The interactive Databricks dashboard visualizes manufacturing production and quality performance.

Key Performance Indicators

KPI	Result
Total Vehicles Produced	Approximately 1.74 million
Total Defects	Approximately 66,930
Overall Defect Rate	3.84%
Manufacturing Plants	4
Vehicle Models	5
Manufacturing Records Processed	10,000

Dashboard Visualizations

1. Total Vehicles Produced: Displays overall manufacturing output.
2. Overall Defect Rate: Shows the percentage of produced vehicles associated with recorded defects.
3. Total Defects: Displays the number of recorded manufacturing defects.
4. Vehicle Production by Model: Compares Camry, Corolla, Highlander, RAV4, and Tacoma.
5. Defect Rate by Manufacturing Plant: Compares Kentucky, Texas, Indiana, and Mississippi.

Dashboard Screenshot

📁 Dataset Description

The synthetic manufacturing dataset contains the following columns:

Column	Description
production_id	Unique production record identifier
production_date	Manufacturing production date
plant	Manufacturing plant location
model	Vehicle model
units_produced	Number of vehicles produced
defect_count	Number of recorded defects

🚀 How to Run the Project

Step 1: Generate Synthetic Data

Execute:

00_Generate_Manufacturing_Data.py

Generate the synthetic manufacturing dataset.

Step 2: Upload Data to Amazon S3

* Create a private S3 bucket.
* Create a raw/ prefix.
* Upload the generated CSV file.

Step 3: Configure AWS S3 Access

In Databricks Unity Catalog:

* Create an external location for the S3 bucket.
* Configure IAM role-based access.
* Enable read-only access.
* Test the connection.

Step 4: Execute Bronze Ingestion

Run:

01_Bronze_Data_Ingestion.py

Read the manufacturing CSV from S3 and write it to the Bronze Delta table.

Step 5: Execute Silver Data Cleaning

Run:

02_Silver_Data_Cleaning..py

Clean, deduplicate, and validate the Bronze data.

Step 6: Execute Gold Analytics

Run:

03_Gold_Manufacturing_Analytics.py

Generate manufacturing production and quality aggregates.

Step 7: Run Spark SQL Analytics

Execute:

04_Spark_SQL_Analytics.py

Analyze the Gold datasets using Spark SQL.

Step 8: Refresh the Dashboard

Refresh the Databricks manufacturing analytics dashboard to display the latest results.

🎯 Project Outcomes

This project demonstrates practical experience with:

* Integrating AWS S3 with Databricks.
* Configuring secure IAM-based cloud storage access.
* Ingesting cloud-hosted CSV data using PySpark.
* Building Bronze, Silver, and Gold data layers.
* Cleaning and validating manufacturing datasets.
* Creating and querying Delta Lake tables.
* Performing analytical aggregations with Spark SQL.
* Developing interactive business intelligence dashboards.
* Managing and documenting a data engineering project using GitHub.

📌 Future Enhancements

* Automate pipeline execution using Databricks Jobs.
* Implement incremental ingestion using Auto Loader.
* Introduce automated data quality tests.
* Add realistic manufacturing data anomalies.
* Implement production monitoring and alerts.
* Build automated data refresh workflows.

⸻

Project Type: Data Engineering Portfolio Project
Dataset: Synthetic Automotive Manufacturing Data
Cloud Platform: AWS
Data Engineering Platform: Databricks
Architecture: Medallion Architecture (Bronze, Silver, Gold)
