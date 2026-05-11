from pyspark.sql.functions import col


def validate_users(df):

    df = df.filter(
        col("user_id").isNotNull()
    )

    df = df.dropDuplicates()

    return df


def validate_customers(df):

    df = df.filter(
        col("monthly_spend") > 0
    )

    df = df.dropDuplicates()

    return df


def validate_api(df):

    df = df.filter(
        col("userId").isNotNull()
    )

    df = df.dropDuplicates()

    return df