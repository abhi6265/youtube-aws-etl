# 🚀 End-to-End AWS ETL Pipeline using Python, Amazon S3, AWS Glue & Amazon Athena

## 📌 Project Status: Completed

This project demonstrates an end-to-end Data Engineering ETL pipeline built using Python and AWS Cloud services.

The pipeline processes YouTube Trending Videos datasets from multiple countries. Raw datasets are processed locally using Python, uploaded to Amazon S3, transformed into Apache Parquet format using AWS Glue, cataloged using AWS Glue Data Catalog, and analyzed using Amazon Athena.

---

# 🏗️ Project Architecture

```text
                 YouTube Trending Dataset
                    (CSV + JSON Files)
                            │
                            ▼
                  Python ETL Pipeline
                            │
          ┌─────────────────┼─────────────────┐
          │                 │                 │
          ▼                 ▼                 ▼
      Extraction        Validation       Transformation
          │                 │                 │
          └─────────────────┼─────────────────┘
                            │
                            ▼
                  Processed Local Data
                            │
                            ▼
                    Amazon S3 Storage
                            │
                            ▼
                  AWS Glue ETL Job
                            │
                            ▼
                Processed Parquet Data
                            │
                            ▼
                  AWS Glue Data Catalog
                            │
                            ▼
                    Amazon Athena
                            │
                            ▼
                    SQL Analytics


⚙️ ETL Workflow

The project follows the following ETL workflow:

EXTRACT
   │
   ▼
Read YouTube Trending CSV datasets
Read YouTube Category JSON files
   │
   ▼
VALIDATE
   │
   ├── Validate dataset structure
   ├── Detect duplicate records
   ├── Check missing values
   └── Detect empty datasets
   │
   ▼
TRANSFORM
   │
   ├── Remove duplicates
   ├── Handle missing values
   ├── Convert data types
   └── Create date-based features
   │
   ▼
LOAD
   │
   ├── Upload data to Amazon S3
   ├── Transform data using AWS Glue
   ├── Store processed data as Parquet
   └── Query data using Amazon Athena



☁️ AWS Architecture

The AWS portion of the project uses the following services:

Amazon S3

Amazon S3 is used as the data lake storage layer.

The bucket stores:

raw/
│
├── csv/
│   └── Raw YouTube Trending CSV datasets
│
└── json/
    └── YouTube category JSON files

processed/
│
└── parquet/
    └── Transformed Parquet datasets



AWS Glue

AWS Glue is used to process raw CSV datasets and transform them into Apache Parquet format.

The Glue ETL job performs:

* Reading raw CSV files from Amazon S3
* Removing duplicate records
* Handling missing values
* Converting numeric data types
* Converting boolean data types
* Converting publish_time into timestamp format
* Creating date-based features
* Writing transformed data to S3 in Parquet format

The Glue ETL script is available in:
glue/glue_etl_job.py


AWS Glue Data Catalog

AWS Glue Data Catalog is used to maintain metadata and table definitions for the datasets stored in Amazon S3.

The project database is:
youtube_etl_db

The datasets are available through Glue Data Catalog tables for:

* CSV data
* JSON category data
* Processed Parquet data

Amazon Athena

Amazon Athena is used to query the processed Parquet datasets using SQL.

The project includes 10 analytical SQL queries covering:

1. Data Quality Analysis
2. Top 10 Videos by Views
3. Top 10 Channels by Total Views
4. Category Popularity Analysis
5. Top 10 Videos by Engagement Rate
6. Monthly Trending Performance
7. Category Engagement Analysis
8. Top Video per Channel
9. Top 10 Videos by Comment Engagement
10. Top Channels by Average Engagement

All Athena SQL queries are stored separately in the sql/ directory.

📂 Project Structure

youtube-aws-etl/
│
├── glue/
│   └── glue_etl_job.py
│
├── python/
│   ├── config.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── s3.py
│   │
│   ├── test_config.py
│   ├── test_extract.py
│   ├── test_transform.py
│   ├── test_profile.py
│   └── test_s3.py
│
├── sql/
│   ├── 01_data_quality.sql
│   ├── 02_top_10_videos_by_views.sql
│   ├── 03_top_10_channels_by_total_views.sql
│   ├── 04_category_popularity_analysis.sql
│   ├── 05_top_10_videos_by_engagement_rate.sql
│   ├── 06_monthly_trending_performance.sql
│   ├── 07_category_engagement_analysis.sql
│   ├── 08_top_video_per_channel.sql
│   ├── 09_top_10_videos_by_comment_engagement.sql
│   └── 10_top_channels_by_average_engagement.sql
│
├── data/
│   ├── raw/
│   │   ├── csv/
│   │   └── json/
│   │
│   └── processed/
│
├── screenshots/
│
├── .gitignore
├── requirements.txt
└── README.md

🐍 Python ETL Pipeline

The local Python ETL pipeline performs the following operations.

Data Extraction

* Reads multiple YouTube Trending CSV datasets
* Reads category JSON datasets
* Includes logging and error handling
* Validates datasets during extraction

Data Validation

The pipeline checks:

* Dataset shape
* Duplicate records
* Missing values
* Empty datasets

Data Cleaning

The pipeline:

* Removes duplicate records
* Handles missing values
* Fills missing text values
* Preserves data consistency

Data Type Conversion

The pipeline converts appropriate fields into usable data types, including:

* Numeric values
* Boolean values
* Date and timestamp values

Feature Engineering

The pipeline creates date-related features from publish_time.

Examples include:

* Publish year
* Publish month
* Publish day
* Publish hour
* Publish weekday

📊 Athena Analytics Queries

The project contains the following SQL analytics queries.

1. Data Quality Analysis

Provides dataset-level statistics such as:

* Total records
* Unique videos
* Unique channels
* Unique categories
* Earliest publish time
* Latest publish time

⸻

2. Top 10 Videos by Views

Identifies the most viewed videos in the dataset.

⸻

3. Top 10 Channels by Total Views

Ranks YouTube channels based on their total accumulated views.

⸻

4. Category Popularity Analysis

Analyzes category performance using:

* Total views
* Trending records
* Unique videos

⸻

5. Top 10 Videos by Engagement Rate

Calculates engagement rate using:
Engagement Rate =
(Likes + Dislikes + Comments)
/
Views
× 100

6. Monthly Trending Performance

Analyzes YouTube trending performance across different months.

⸻

7. Category Engagement Analysis

Compares engagement metrics across different video categories.

⸻

8. Top Video per Channel

Identifies the highest-performing video for each YouTube channel.

⸻

9. Top 10 Videos by Comment Engagement

Identifies videos with high audience discussion and comment activity.

⸻

10. Top Channels by Average Engagement

Ranks channels based on their average engagement performance.

⸻

🛠️ Technologies Used

Programming

* Python
* Pandas
* JSON
* Logging

AWS Cloud Services

* Amazon S3
* AWS Glue
* AWS Glue Data Catalog
* Amazon Athena

Data Engineering

* ETL
* Data Validation
* Data Cleaning
* Data Transformation
* Feature Engineering
* Apache Parquet
* SQL Analytics

Development Tools

* Git
* GitHub
* VS Code

⸻

📊 Dataset

This project uses the YouTube Trending Videos Dataset.

The dataset contains trending video information from multiple countries.

Countries included:

* 🇨🇦 Canada
* 🇫🇷 France
* 🇩🇪 Germany
* 🇬🇧 Great Britain
* 🇮🇳 India
* 🇯🇵 Japan
* 🇰🇷 South Korea
* 🇲🇽 Mexico
* 🇷🇺 Russia
* 🇺🇸 United States

⸻

▶️ How to Run the Local Python Pipeline

1. Clone the Repository

git clone https://github.com/abhi6265/youtube-aws-etl.git

2. Navigate to the Project
cd youtube-aws-etl

3. Create a Virtual Environment
python -m venv venv

4. Activate the Virtual Environment

macOS/Linux:
source venv/bin/activate

Windows
venv\Scripts\activate

5. Install Dependencies
pip install -r requirements.txt

6. Run the ETL Pipeline

Navigate to the Python directory:
cd python
Run the pipeline:
python test_transform.py

☁️ AWS Pipeline Execution

The AWS workflow follows these steps:

Step 1

Upload raw CSV and JSON datasets to Amazon S3.

Step 2

Run the AWS Glue ETL Job.

Step 3

AWS Glue reads the raw data from S3.

Step 4

The Glue job transforms and cleans the data.

Step 5

Processed data is written back to Amazon S3 in Apache Parquet format.

Step 6

AWS Glue Data Catalog provides metadata for the datasets.

Step 7

Amazon Athena queries the processed Parquet data.

Step 8

Run analytical SQL queries from the sql/ directory.

⸻

📈 Project Completion Status

Local Python ETL

* Data Extraction
* Data Validation
* Duplicate Removal
* Missing Value Handling
* Data Type Conversion
* Datetime Feature Engineering
* Processed Data Export
* Modular Project Structure
* Logging

AWS Cloud Integration

* Amazon S3 Integration
* Upload Data to Amazon S3
* AWS Glue ETL Job
* Processed Parquet Pipeline
* AWS Glue Data Catalog Integration
* Amazon Athena Queries
* SQL Analytics Queries

⸻

🎯 Project Outcome

This project demonstrates a complete Data Engineering workflow from local data processing to cloud-based analytics.

The pipeline is capable of:

* Extracting raw YouTube Trending datasets
* Validating data quality
* Cleaning and transforming datasets
* Creating derived features
* Uploading data to Amazon S3
* Processing cloud data using AWS Glue
* Converting datasets into Apache Parquet format
* Managing dataset metadata with AWS Glue Data Catalog
* Querying datasets using Amazon Athena
* Performing analytical SQL queries on processed data

⸻

👨‍💻 Author

Abhishek Kumar Singh

GitHub: https://github.com/abhi6265

Repository:

https://github.com/abhi6265/youtube-aws-etl
