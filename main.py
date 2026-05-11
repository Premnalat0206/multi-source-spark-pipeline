from pyspark.sql import SparkSession

# Config Imports
from config.config import (
    JSON_USERS_PATH,
    CSV_CUSTOMERS_PATH,
    API_RESPONSE_PATH,
    UNIFIED_CUSTOMER_OUTPUT,
    CUSTOMER_ACTIVITY_OUTPUT,
    ACTIVE_SUBSCRIPTIONS_OUTPUT,
    APP_NAME
)

# Ingestion Imports
from src.ingestion.json_ingestion import (
    read_users_json
)

from src.ingestion.csv_ingestion import (
    read_customers_csv
)

from src.ingestion.api_ingestion import (
    read_api_data
)

# Validation Imports
from src.validation.validate import (
    validate_users,
    validate_customers,
    validate_api
)

# Transformation Imports
from src.transformation.transform import (
    transform_data
)

# Loading Import
from src.loading.load import write_csv

# Logger Import
from src.utils.logger import logger


def main():

    spark = SparkSession.builder \
        .appName(APP_NAME) \
        .config(
            "spark.hadoop.fs.file.impl",
            "org.apache.hadoop.fs.LocalFileSystem"
        ) \
        .config(
            "spark.hadoop.fs.AbstractFileSystem.file.impl",
            "org.apache.hadoop.fs.local.LocalFs"
        ) \
        .getOrCreate()

    try:

        # -----------------------------
        # Pipeline Started
        # -----------------------------

        logger.info("Pipeline Started")

        print("Pipeline Started")

        # -----------------------------
        # Read Sources
        # -----------------------------

        users_df = read_users_json(
            spark,
            JSON_USERS_PATH
        )

        customers_df = read_customers_csv(
            spark,
            CSV_CUSTOMERS_PATH
        )

        api_df = read_api_data(
            spark,
            API_RESPONSE_PATH
        )

        logger.info("Sources Loaded Successfully")

        print("Sources Loaded Successfully")

        # -----------------------------
        # Validation
        # -----------------------------

        users_df = validate_users(
            users_df
        )

        customers_df = validate_customers(
            customers_df
        )

        api_df = validate_api(
            api_df
        )

        logger.info("Validation Completed")

        print("Validation Completed")

        # -----------------------------
        # Transformation
        # -----------------------------

        unified_df = transform_data(
            users_df,
            customers_df,
            api_df
        )

        # Cache dataframe
        unified_df.cache()

        logger.info("Transformation Completed")

        print("Transformation Completed")

        # -----------------------------
        # Generate Outputs
        # -----------------------------

        customer_activity_df = unified_df.select(
            "user_id",
            "customer_name",
            "activity_type",
            "country"
        )

        active_subscriptions_df = unified_df.filter(
            unified_df.status == "Active"
        )

        logger.info("Output DataFrames Created")

        print("Output DataFrames Created")

        # -----------------------------
        # Write Outputs
        # -----------------------------

        write_csv(
            unified_df,
            UNIFIED_CUSTOMER_OUTPUT
        )

        write_csv(
            customer_activity_df,
            CUSTOMER_ACTIVITY_OUTPUT
        )

        write_csv(
            active_subscriptions_df,
            ACTIVE_SUBSCRIPTIONS_OUTPUT
        )

        logger.info(
            "Pipeline Completed Successfully"
        )

        print(
            "Pipeline Completed Successfully"
        )

    except Exception as e:

        logger.error(f"Pipeline Failed: {e}")

        print(f"Pipeline Failed: {e}")

    finally:

        spark.stop()


if __name__ == "__main__":

    main()