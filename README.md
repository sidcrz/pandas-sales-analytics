# 🧩 Customer Sales Analytics — Mini Data Engineering Project

A simple yet powerful **ETL pipeline built with Python and pandas**, designed to mimic a real-world data engineering workflow.  

This project takes raw CSV data for customers, orders, and exchange rates, cleans and transforms it into analytics-ready datasets, and produces useful business insights like total revenue, top customers, and monthly sales trends.  

I built and deployed this entire project on a **Google Cloud VM**, just like a real production environment.

---

## 🚀 Project Overview

**Goal:**  
To simulate an end-to-end data pipeline — extract, transform, and load (ETL) — using lightweight tools that data engineers rely on every day.  

Here’s what happens inside the pipeline:
1. **Extract** customer, order, and exchange rate data from raw CSV files.  
2. **Transform** the data by merging, cleaning, and enriching it with local currency calculations.  
3. **Load** the final analytics outputs into clean CSV reports that can directly feed into dashboards.

---

## ⚙️ Tech Stack

- 🐍 **Python (pandas)** — data manipulation and transformation  
- 🗂️ **CSV files** — simulating data from different systems  
- ☁️ **Google Cloud VM (Ubuntu)** — production-like environment  
- 🧰 **Linux + Git** — for scripting and version control  

---

## 🧱 Architecture Diagram

```text
        +------------------------+
        |      Raw Data (CSV)    |
        | customers.csv          |
        | orders.csv             |
        | exchange_rates.csv     |
        +-----------+------------+
                    |
                    v
        +------------------------+
        |   Transform (pandas)   |
        | - Join customers/orders|
        | - Add currency rates   |
        | - Compute local amount |
        | - Aggregate insights   |
        +-----------+------------+
                    |
                    v
        +------------------------+
        |   Clean Data (Output)  |
        | cleaned_sales.csv      |
        | revenue_by_country.csv |
        | top_customers.csv      |
        | monthly_sales.csv      |
        +------------------------+
