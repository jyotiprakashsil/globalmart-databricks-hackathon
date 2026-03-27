`# Write your code here`
spark.sql("CREATE CATALOG IF NOT EXISTS globalmart")
spark.sql("CREATE SCHEMA IF NOT EXISTS globalmart.raw")
spark.sql("CREATE VOLUME IF NOT EXISTS globalmart.raw.raw_landing")

from pyspark.sql.functions import input_file_name, current_timestamp

def ingest_bronze(entity_name, file_format="csv"):
    
    df = (
        spark.readStream
        .format("cloudFiles")
        .option("cloudFiles.format", file_format)
        .option("header", "true")
        .option("inferSchema", "true")
        .option("cloudFiles.schemaEvolutionMode", "addNewColumns")  # Handles schema differences
        .load(f"/Volumes/globalmart/raw/raw_landing/*/{entity_name}*")
    )
    
    df = df.withColumn("source_file", input_file_name()) \
           .withColumn("load_timestamp", current_timestamp())
    
    (
        df.writeStream
        .format("delta")
        .option("checkpointLocation", f"/Volumes/globalmart/raw/checkpoints/{entity_name}")
        .trigger(availableNow=True)   # Batch-style execution
        .toTable(f"globalmart.raw.{entity_name}")
    )

    entities = ["customers", "orders", "transactions", "returns", "products", "vendors"]

for entity in entities:
    ingest_bronze(entity)