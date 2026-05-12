from pyspark.sql import SQLContext
from pyspark.sql import HiveContext
from pyspark import SparkContext
 
# Initialize old contexts - deprecated
sc = SparkContext()
sqlContext = SQLContext(sc)
hiveContext = HiveContext(sc)
 
# Old DBFS mount - deprecated
dbutils.fs.mount(
    source="wasbs://container@storage.blob.core.windows.net",
    mount_point="/mnt/mydata"
)
 
# Old CSV format - deprecated
df = spark.read.format("com.databricks.spark.csv") \
    .option("header", "true") \
    .load("/mnt/mydata/sales.csv")
 
# Query using old context
result = sqlContext.sql("SELECT * FROM sales_table")
result.show()
