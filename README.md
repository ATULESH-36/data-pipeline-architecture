# 📊 End-to-End Data Pipeline using Python (OOP)

## 🚀 Project Overview

Built a scalable end-to-end data pipeline using Python and OOP principles on a real-world e-commerce dataset (Olist). The pipeline handles data ingestion, validation, transformation, feature engineering, and business insights generation.

---
## 📥 Dataset

This project uses the **Brazilian E-Commerce Public Dataset (Olist)** available on Kaggle.

🔗 Download from: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

After downloading, place the CSV files inside the following directory:

```
data/raw/
```

Expected files include:

* olist_customers_dataset.csv
* olist_orders_dataset.csv
* olist_order_items_dataset.csv
* olist_order_payments_dataset.csv
* olist_products_dataset.csv

> ⚠️ Note: Raw data files are not included in this repository to keep it lightweight.


## 🏗️ Architecture

* **Config Module** → Centralized configuration
* **Data Ingestion** → Multi-source CSV loading
* **Data Validation** → Schema, null, duplicate, and key checks
* **Data Transformation** → Data cleaning and multi-table joins
* **Feature Engineering** → Creation of business features (CLV, delivery delay, order frequency)
* **Insights Module** → Business analysis and report generation

---

## 📊 Key Features

* Config-driven pipeline design
* Multi-table data integration
* Robust data validation system
* Feature engineering for business metrics
* Automated report generation

---

## 📈 Key Insights

* Top revenue-generating cities identified
* High-performing product categories analyzed
* Monthly sales trends observed
* Customer lifetime value (CLV) computed
* Delivery performance evaluated

---

## 🛠️ Tech Stack

* Python
* Pandas
* OOP (Object-Oriented Programming)

---

## ▶️ How to Run

```bash
python main.py
```

---

## 📁 Output

* Cleaned dataset
* Summary reports (CSV files)
* Business insights

---

## 🎯 Business Impact

This pipeline enables data-driven decision-making by transforming raw data into actionable insights, helping businesses optimize sales, logistics, and customer engagement strategies.
