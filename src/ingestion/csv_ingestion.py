from pyspark.sql import SparkSession
from pyspark.sql import DataFrame


def read_customers_csv(
    spark: SparkSession,
    path: str
) -> DataFrame:

    df = spark.read.csv(
        path,
        header=True,
        inferSchema=True
    )

    return df