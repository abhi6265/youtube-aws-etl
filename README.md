# 🚀 End-to-End AWS ETL Pipeline using Python (In Progress)

> 🚧 **Project Status:** In Progress
>
> ✅ Python ETL Pipeline Completed  
> 🔄 AWS Integration (Amazon S3, AWS Glue, Athena, Lambda & Terraform) Currently Under Development

---

# 📌 Project Overview

This project aims to build a **production-style End-to-End AWS ETL Pipeline** using **Python** and **AWS Cloud Services**.

The current implementation focuses on building a robust local ETL pipeline that extracts, validates, transforms, and processes YouTube Trending datasets from multiple countries.

In the upcoming phases, the pipeline will be extended to AWS using Amazon S3, AWS Glue, Athena, Lambda, and Terraform to simulate a real-world Data Engineering workflow.

---

# 🏗️ Project Architecture

```text
                YouTube Trending Dataset
               (CSV + JSON Files)
                        │
                        ▼
              Python Extraction Layer
                        │
                        ▼
               Data Validation Layer
                        │
                        ▼
              Data Transformation Layer
        • Remove Duplicates
        • Handle Missing Values
        • Convert Data Types
        • Feature Engineering
                        │
                        ▼
             Processed CSV Datasets
                        │
                        ▼
              Amazon S3 (Upcoming)
                        │
                        ▼
          AWS Glue Crawlers (Upcoming)
                        │
                        ▼
        AWS Glue Data Catalog (Upcoming)
                        │
                        ▼
            Amazon Athena (Upcoming)
                        │
                        ▼
            Analytics & SQL Queries
```

---

# 📂 Project Structure

```text
youtube-aws-etl/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── python/
│   ├── config.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── test_transform.py
│   └── test_profile.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

# ⚙️ Features Implemented

## ✅ Data Extraction

- Read multiple CSV datasets
- Read category JSON files
- Logging throughout extraction
- Dataset validation

---

## ✅ Data Validation

- Validate dataset shape
- Count duplicate rows
- Analyze missing values
- Detect empty datasets

---

## ✅ Data Cleaning

- Remove duplicate records
- Fill missing descriptions
- Preserve data consistency

---

## ✅ Data Type Conversion

- Convert `publish_time` from string to datetime

---

## ✅ Feature Engineering

Generated the following features from `publish_time`:

- publish_date
- publish_year
- publish_month
- publish_day
- publish_hour
- publish_weekday

---

## ✅ Processed Data Export

Save cleaned datasets into the processed directory for downstream analytics.

---

# 🛠️ Technologies Used

### Current

- Python
- Pandas
- JSON
- Logging
- Git
- GitHub

### Upcoming

- Amazon S3
- AWS Glue
- AWS Athena
- AWS Lambda
- Terraform

---

# ▶️ How to Run

### Clone the repository

```bash
git clone https://github.com/abhi6265/youtube-aws-etl.git
```

### Navigate to the project

```bash
cd youtube-aws-etl/python
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the ETL Pipeline

```bash
python test_transform.py
```

---

# 📊 Dataset

This project uses the **YouTube Trending Videos Dataset**, containing trending videos from multiple countries.

### Countries Included

- 🇨🇦 Canada
- 🇫🇷 France
- 🇩🇪 Germany
- 🇬🇧 Great Britain
- 🇮🇳 India
- 🇯🇵 Japan
- 🇰🇷 South Korea
- 🇲🇽 Mexico
- 🇷🇺 Russia
- 🇺🇸 United States

---

# 📈 Current Progress

## ✅ Completed

- ✔ Data Extraction
- ✔ Data Validation
- ✔ Duplicate Removal
- ✔ Missing Value Handling
- ✔ Data Type Conversion
- ✔ Datetime Feature Engineering
- ✔ Processed Data Export
- ✔ Modular Project Structure
- ✔ Logging

---

## 🚧 In Progress

- Amazon S3 Integration
- AWS Glue Crawlers
- AWS Glue Data Catalog
- Amazon Athena
- AWS Lambda Automation
- Infrastructure as Code using Terraform

---

# 🎯 Project Roadmap

- ✅ Extraction Layer
- ✅ Transformation Layer
- ✅ Validation Layer
- ✅ Feature Engineering
- ✅ Processed Data Export
- 🔄 Upload Processed Data to Amazon S3
- ⏳ AWS Glue Crawlers
- ⏳ AWS Glue Data Catalog
- ⏳ Amazon Athena
- ⏳ AWS Lambda Automation
- ⏳ Terraform Infrastructure
- ⏳ End-to-End Cloud ETL Pipeline

---

# 🎯 Final Goal

Build a production-ready Data Engineering pipeline capable of:

- Extracting raw datasets
- Cleaning and transforming data
- Storing processed data in Amazon S3
- Automatically discovering schemas using AWS Glue Crawlers
- Querying data using Amazon Athena
- Automating workflows using AWS Lambda
- Managing cloud infrastructure using Terraform

This repository is actively being developed and will be updated as new AWS components are implemented.

---

# 👨‍💻 Author

**Abhishek Kumar Singh**

GitHub: https://github.com/abhi6265

---

⭐ **If you found this project useful, consider giving it a star!**
