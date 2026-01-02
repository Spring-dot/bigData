from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# Create Spark session
spark = SparkSession.builder \
    .appName("ClickstreamETL") \
    .config("spark.ui.showConsoleProgress", "false") \
    .getOrCreate()

print("🚀 Starting Spark ETL job...")

# Load CSV data
df = spark.read.csv("data/clickstream_raw.csv", header=True, inferSchema=True)

# Basic data cleaning
df = df.na.drop(subset=["user_id", "product_id", "event_type"])

# Aggregate counts
aggregated = (
    df.groupBy("product_id", "event_type")
      .count()
      .withColumnRenamed("count", "event_count")
)

# Save output
aggregated.write.mode("overwrite").parquet("data/processed/aggregated_data.parquet")

print("✅ ETL completed. Output saved to data/processed/aggregated_data.parquet")

spark.stop()
