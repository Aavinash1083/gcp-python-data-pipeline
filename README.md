# GCP + Python End-to-End Data Pipeline

This project demonstrates an end-to-end data ingestion pipeline using Python and Google Cloud Platform.

## 🚀 Project Overview
The pipeline automates loading sales data from a local CSV file into Google BigQuery using Google Cloud Storage as an intermediate staging layer.

## 🔄 Data Flow
CSV → Python → Google Cloud Storage → BigQuery → Python Validation

## 🛠️ Tech Stack
- Python 3.11
- Google Cloud Storage
- BigQuery
- Pandas
- Google Cloud SDK (ADC Authentication)

## 📂 Project Structure


## 🔐 Authentication
Uses Application Default Credentials (ADC) via:



## ▶️ How to Run
```bash
pip install -r requirements.txt
python pipeline_python311.py
