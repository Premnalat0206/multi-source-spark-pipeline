# PySpark Multi-Source Data Integration Pipeline

## Project Overview

This project is a modular PySpark-based multi-source data integration pipeline designed to ingest, validate, standardize, and consolidate customer data from multiple heterogeneous sources.

The pipeline processes data from:
- JSON files
- CSV files
- Simulated API responses

The project demonstrates real-world data engineering concepts such as:
- Multi-source ingestion
- Schema harmonization
- Data validation
- Source standardization
- Distributed data processing
- Modular ETL architecture
- Spark optimization techniques

The pipeline generates unified customer datasets and integration-ready analytical outputs for downstream business processing.

---

# Project Architecture

```text
                +-------------------+
                |   Data Sources    |
                |-------------------|
                | JSON Files        |
                | CSV Files         |
                | API Responses     |
                +-------------------+
                          |
                          v
                +-------------------+
                | Ingestion Layer   |
                |-------------------|
                | JSON Ingestion    |
                | CSV Ingestion     |
                | API Ingestion     |
                +-------------------+
                          |
                          v
                +-------------------+
                | Validation Layer  |
                |-------------------|
                | Null Handling     |
                | Duplicate Removal |
                | Data Filtering    |
                +-------------------+
                          |
                          v
                +-------------------+
                | Transformation    |
                |-------------------|
                | Schema Alignment  |
                | Source Tracking   |
                | Multi-Source Join |
                +-------------------+
                          |
                          v
                +-------------------+
                | Integration Layer |
                |-------------------|
                | Unified Customer  |
                | Consolidated Data |
                +-------------------+
                          |
                          v
                +-------------------+
                | Output Layer      |
                |-------------------|
                | CSV Output Files  |
                +-------------------+

Features
Multi-source data ingestion
JSON ingestion using PySpark
CSV ingestion using Spark DataFrames
Simulated API ingestion workflow
Schema standardization across sources
Data validation and cleansing
Source tracking implementation
Multi-source joins and integration
Unified customer data generation
Distributed data processing using PySpark
Spark optimization using repartitioning and caching
Logging and exception handling
Modular ETL architecture

Tech Stack
Python
PySpark
Spark SQL
Pandas
Faker
Git & GitHub

Data Sources
1. JSON Source
Contains customer master data.
Columns:
user_id
customer_name
country
email

2. CSV Source
Contains subscription and payment data.
Columns:
customerId
subscription_type
monthly_spend
status

3. API Source
Contains simulated customer activity data.
Columns:
userId
postId
activity_type
timestamp

ETL Pipeline Flow

1. Data Ingestion
The ingestion layer reads data from:
JSON files
CSV files
API response files
using PySpark DataFrame APIs.

2. Data Validation
Validation layer performs:
Null value filtering
Duplicate removal
Invalid data filtering
Data quality checks

3. Schema Standardization
The transformation layer standardizes inconsistent column names across sources.
Example:
Source	Original Column	Standardized Column
API	userId	user_id
CSV	customerId	user_id
JSON	user_id	user_id

4. Data Integration
The pipeline integrates all sources using PySpark joins to create consolidated customer datasets.

5. Output Generation
Generated outputs:
Unified customer dataset
Customer activity report
Active subscriptions report
Spark Optimization Techniques

The project includes:
Repartitioning for parallel processing optimization
Caching for avoiding recomputation
Modular transformations for scalable ETL execution
Logging

Pipeline execution logs are generated inside:
logs/pipeline.log

The logs track:

Pipeline start and completion
Source ingestion
Validation execution
Transformation execution
Output generation
Error handling

Project Structure
pyspark-multi-source-data-integration/
│
├── config/
│   └── config.py
│
├── data/
│   └── raw/
│       ├── users.json
│       ├── customers.csv
│       └── api_response.json
│
├── logs/
├── output/
│
├── src/
│   │
│   ├── ingestion/
│   │   ├── api_ingestion.py
│   │   ├── csv_ingestion.py
│   │   └── json_ingestion.py
│   │
│   ├── validation/
│   │   └── validate.py
│   │
│   ├── transformation/
│   │   └── transform.py
│   │
│   ├── loading/
│   │   └── load.py
│   │
│   └── utils/
│       └── logger.py
│
├── generate_data.py
├── main.py
├── README.md
└── requirements.txt

How To Run
1. Install Dependencies
pip install -r requirements.txt
2. Generate Synthetic Data
python generate_data.py
3. Run Pipeline
python main.py
Output Files

Generated outputs:

output/
│
├── unified_customer_data/
├── customer_activity_report/
└── active_subscriptions/
Pipeline Execution

The pipeline execution includes:
Multi-source ingestion
Validation
Schema harmonization
Data integration
Output generation
Logging

Successful execution generates:
Consolidated customer datasets
Activity reports
Subscription reports

Future Improvements:-
Apache Airflow orchestration
AWS S3 integration
Parquet-based storage
Incremental data ingestion
Docker containerization
Real-time streaming with Kafka

Author
Premnalat