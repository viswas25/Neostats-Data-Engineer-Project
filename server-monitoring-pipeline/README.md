# Server Monitoring Data Pipeline

## Project Overview

This project implements an end-to-end data engineering pipeline** to monitor virtual server performance and resource utilization.
The pipeline ingests server logs from a CSV file, performs data quality validation and transformation, and loads the processed dataset into SQL Server for analytics and visualization.

The final dataset is used to build a Power BI dashboard that provides insights into server performance, health status, and resource consumption.

---

# Architecture

Source CSV
↓
Python Ingestion Script
↓
SQL Server Raw Table (`server_logs_raw`)
↓
Data Quality Checks + Transformation (Python)
↓
SQL Server Analytics Table (`server_metrics`)
↓
Power BI Dashboard

---

# Technologies Used

Python
Pandas
PyODBC
SQL Server
Power BI

---

# Dataset Description

The dataset contains server monitoring logs with metrics related to system performance.

 Column           Description                
 ---------------  -------------------------- 
 server_id        Unique server identifier   
 hostname         Server hostname            
 ip_address       Server IP address          
 os_type          Operating system type      
 server_location  Physical server location   
 cpu_utilization  CPU utilization percentage 
 memory_usage     Memory usage percentage    
 disk_io          Disk IO utilization        
 network_in       Incoming network traffic   
 network_out      Outgoing network traffic   
 uptime           Total uptime hours         
 downtime         Total downtime hours       
 admin_name       Administrator name         
 admin_email      Administrator email        
 admin_phone      Administrator phone number
 log_timestamp    Timestamp of server log    



# Data Ingestion

The ingestion process loads server log data from a CSV file into a raw SQL Server table.

### Raw Table

`server_logs_raw`

The ingestion script performs:

* CSV parsing
* Column mapping
* Datatype conversion
* Initial validation

Script used:

scripts/ingest_data.py

---

# Data Quality Checks

Data quality validation is performed before transformation to ensure reliable analytics.

The following checks are implemented:

• Duplicate record removal
• Missing value handling
• Numeric datatype validation
• Range validation for CPU and memory values
• Timestamp validation

Example validations:

* CPU utilization must be between 0 and 100
* Memory usage must be between 0 and 100
* Network traffic cannot be negative
* Invalid timestamps are removed

---

# PII Handling

Sensitive information is masked during transformation to ensure privacy and data governance.

The following fields are masked:

 Field        Masking Logic         
 -----------  --------------------- 
 admin_email  Masked to ***@domain  
 admin_phone  Last digits preserved 
 ip_address   Partially masked      

Example:

Original → [john@example.com](mailto:john@example.com)
Masked → ***@example.com

---

# Data Transformation

The transformation stage enriches the dataset by generating derived metrics.

### Derived Columns

| Column        | Description                 |
| ------------- | --------------------------- |
| cpu_status    | CPU health classification   |
| memory_status | Memory usage classification |
| server_health | Overall server health       |

Example classification logic:

CPU Status

* Critical (>80%)
* Warning (60-80%)
* Normal (<60%)

Server Health

* Unhealthy
* Moderate
* Healthy

Transformed data is stored in:

`server_metrics`

---

# Analytics Table

The `server_metrics` table contains cleaned and enriched data used for reporting.

It includes:

* server information
* performance metrics
* derived health indicators
* masked PII fields

---

# Power BI Dashboard

The Power BI dashboard visualizes server performance and infrastructure health.

### Dashboard Features

• CPU utilization trend
• Memory usage trend
• Server health distribution
• Server performance by location
• Top servers by CPU utilization
• KPI cards for average CPU and memory usage

Filters allow users to analyze data by:

* server location
* operating system
* hostname

---

# Project Structure

server-monitoring-data-pipeline

data/
Sample_Data_Ingestion.csv

scripts/
ingest_data.py
transform_data.py

sql/
create_raw_table.sql
create_metrics_table.sql

powerbi/
server_monitoring_dashboard.pbix

docs/
architecture_diagram.png

README.md

---

# How to Run the Pipeline

1. Load CSV data using the ingestion script

python scripts/ingest_data.py

2. Run the transformation script

python scripts/transform_data.py

3. Verify data in SQL Server

SELECT * FROM server_metrics

4. Connect Power BI to the SQL Server database.

---

# Key Outcomes

The pipeline demonstrates:

• Data ingestion from external sources
• Data quality validation
• Secure handling of sensitive data
• Data transformation and enrichment
• Analytical reporting using Power BI

This solution enables proactive monitoring of server performance and helps identify potential infrastructure issues.

---

# Future Improvements

• Real-time data ingestion using streaming pipelines
• Automated scheduling using workflow orchestration tools
• Alerting system for critical server conditions
• Integration with cloud monitoring platforms
