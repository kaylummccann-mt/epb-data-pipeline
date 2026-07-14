import pytest
from pyspark.sql import SparkSession
import logging


@pytest.fixture(scope="session")
def spark(tmp_path_factory):
    """Sets up a local Spark session configured with Iceberg Hadoop Catalog."""
    warehouse_path = str(tmp_path_factory.mktemp("iceberg_warehouse"))

    spark_session = (
        SparkSession.builder.appName("IcebergUnitTests")
        .config(
            "spark.jars.packages",
            "org.apache.iceberg:iceberg-spark-runtime-3.5_2.12:1.7.1",
        )
        .config(
            "spark.sql.extensions",
            "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions",
        )
        .config("spark.sql.catalog.local", "org.apache.iceberg.spark.SparkCatalog")
        .config("spark.sql.catalog.local.type", "hadoop")
        .config("spark.sql.catalog.local.warehouse", warehouse_path)
        .getOrCreate()
    )
    yield spark_session
    spark_session.stop()


@pytest.fixture
def logger():
    class Logger:
        def info(self, message):
            return
