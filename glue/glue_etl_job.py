import sys
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql.functions import col, to_timestamp, year, month

# --------------------------------------------------
# 1. Initialize Glue Job
# --------------------------------------------------

args = getResolvedOptions(sys.argv, ['JOB_NAME'])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# --------------------------------------------------
# 2. Read Raw CSV Data
# --------------------------------------------------

input_path = "s3://abhi6265-youtube-aws-etl/raw/csv/"

df = spark.read \
    .option("header", "true") \
    .option("inferSchema", "false") \
    .csv(input_path)

print("===== RAW DATA =====")
print(f"Raw Rows: {df.count()}")

# --------------------------------------------------
# 3. Remove Exact Duplicate Rows
# --------------------------------------------------

df = df.dropDuplicates()

print("===== AFTER DUPLICATE REMOVAL =====")
print(f"Rows After Deduplication: {df.count()}")

# --------------------------------------------------
# 4. Handle NULL Values
# --------------------------------------------------

text_columns = [
    "title",
    "channel_title",
    "tags",
    "thumbnail_link",
    "description"
]

numeric_columns = [
    "category_id",
    "views",
    "likes",
    "dislikes",
    "comment_count"
]

boolean_columns = [
    "comments_disabled",
    "ratings_disabled",
    "video_error_or_removed"
]

# Text columns
df = df.fillna("Unknown", subset=text_columns)

# Numeric columns
df = df.fillna("0", subset=numeric_columns)

# Boolean columns
df = df.fillna("false", subset=boolean_columns)

# --------------------------------------------------
# 5. Convert Data Types
# --------------------------------------------------

df = df \
    .withColumn("category_id", col("category_id").cast("integer")) \
    .withColumn("views", col("views").cast("long")) \
    .withColumn("likes", col("likes").cast("long")) \
    .withColumn("dislikes", col("dislikes").cast("long")) \
    .withColumn("comment_count", col("comment_count").cast("long")) \
    .withColumn(
        "publish_time",
        to_timestamp(col("publish_time"), "yyyy-MM-dd'T'HH:mm:ss.SSS'Z'")
    )

# --------------------------------------------------
# 6. Convert Boolean Columns
# --------------------------------------------------

df = df \
    .withColumn(
        "comments_disabled",
        col("comments_disabled").cast("boolean")
    ) \
    .withColumn(
        "ratings_disabled",
        col("ratings_disabled").cast("boolean")
    ) \
    .withColumn(
        "video_error_or_removed",
        col("video_error_or_removed").cast("boolean")
    )

# --------------------------------------------------
# 7. Create Derived Date Columns
# --------------------------------------------------

df = df \
    .withColumn("publish_year", year(col("publish_time"))) \
    .withColumn("publish_month", month(col("publish_time")))

# --------------------------------------------------
# 8. Display Final Schema
# --------------------------------------------------

print("===== FINAL SCHEMA =====")
df.printSchema()

# --------------------------------------------------
# 9. Display Sample Transformed Data
# --------------------------------------------------

print("===== TRANSFORMED DATA SAMPLE =====")
df.show(5, truncate=False)

# --------------------------------------------------
# 10. Write Data as Parquet
# --------------------------------------------------

output_path = "s3://abhi6265-youtube-aws-etl/processed/parquet/"

df.write \
    .mode("overwrite") \
    .parquet(output_path)

print("===== ETL COMPLETED =====")
print(f"Processed data written to: {output_path}")

# --------------------------------------------------
# 11. Commit Glue Job
# --------------------------------------------------

job.commit()