# GlobalMart Retail Data Intelligence Platform (Databricks Hackathon)

## Overview
This project implements an end-to-end Data Intelligence Platform on Databricks to solve:

1. Revenue Audit Failure
2. Returns Fraud Exposure
3. Inventory Blindspot

## Architecture
- Medallion Architecture (Bronze → Silver → Gold)
- Unity Catalog for governance
- Delta Live Tables for pipelines
- Databricks SQL + Genie for BI
- GenAI layer for insights

## Project Structure
- 01_Problem_Statement → Business context
- 02_Architecture_Design → Architecture docs
- 03_Bronze → Raw ingestion
- 04_Silver → Data quality & harmonization
- 05_Dimensional_Model → Fact & dimension design
- 06_Gold → Aggregations & business layer
- 07_AI_Data_Quality → AI explanations
- 08_Returns_Fraud → Fraud detection + AI briefs
- 09_Product_Intelligence → RAG + Genie
- 10_Executive_BI → AI summaries
- 11_Final_Submission → Consolidated deliverables

## Technologies Used
- Databricks (Delta Lake, DLT, Unity Catalog)
- PySpark / SQL
- FAISS + Sentence Transformers
- Databricks Foundation Models
- Genie (NLQ)

## How to Run
1. Load datasets into Unity Catalog volumes
2. Run Bronze ingestion notebooks
3. Run Silver pipelines (DLT)
4. Run Gold aggregations
5. Execute GenAI notebooks