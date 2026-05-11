from pyspark.sql.functions import (
    col,
    lit
)


def transform_data(
    users_df,
    customers_df,
    api_df
):

    # -----------------------------
    # Standardize Column Names
    # -----------------------------

    customers_df = customers_df.withColumnRenamed(
        "customerId",
        "user_id"
    )

    api_df = api_df.withColumnRenamed(
        "userId",
        "user_id"
    )

    # -----------------------------
    # Add Source Tracking
    # -----------------------------

    users_df = users_df.withColumn(
        "source_system",
        lit("json")
    )

    customers_df = customers_df.withColumn(
        "source_system",
        lit("csv")
    )

    api_df = api_df.withColumn(
        "source_system",
        lit("api")
    )

    # -----------------------------
    # Join DataFrames
    # -----------------------------

    unified_df = users_df.join(
        customers_df,
        on="user_id",
        how="inner"
    )

    unified_df = unified_df.join(
        api_df,
        on="user_id",
        how="inner"
    )

    # -----------------------------
    # Repartition
    # -----------------------------

    unified_df = unified_df.repartition(4)

    return unified_df