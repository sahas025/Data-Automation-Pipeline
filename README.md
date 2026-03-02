# Data Automation Pipeline for Sales Reporting

## 📋 Overview
This project automates the cleaning, validation, and transformation of raw sales data. It replaces manual Excel-based reporting with a reproducible Python pipeline, ensuring data consistency and reducing processing time.

## 🚀 Features
- **Automated Data Cleaning:** Standardizes date formats, removes whitespace, and handles missing values.
- **Validation & Anomaly Detection:** Identifies missing customer IDs, cancelled orders (negative quantities), and zero-value transactions.
- **Error Logging:** Separates invalid records into a dedicated log file for audit purposes.
- **Dashboard-Ready Output:** Enriches data with calculated fields (Total Amount, Transaction Month, High Value Flags) for BI tools.

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/sahas025/Data-Automation-Pipeline.git
   cd Data_Automation_Project