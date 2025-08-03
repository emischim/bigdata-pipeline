from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("SampleJob").getOrCreate()
df = spark.read.csv("data/input.csv", header=True)
df.printSchema()
df.show() 
