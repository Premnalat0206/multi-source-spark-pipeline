from pyspark.sql import SparkSession
from pyspark.sql import DataFrame


def read_api_data(
    spark: SparkSession,
    path: str
) -> DataFrame:

    df = spark.read.option(
        "multiLine",
        True
    ).json(path)

    return df