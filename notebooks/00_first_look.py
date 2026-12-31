# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# Phase 0: check that Spark can read the daily event files 


# COMMAND ----------

# Phase 0: check that Spark can read the daily event files

events_path= "/Volumes/workspace/order_to_cash/landing/events"


# COMMAND ----------

# Read all daily files into one DataFrame

events= spark.read.option("header",True).csv(events_path)


# COMMAND ----------

# Every column is read as a string; types are fixed in the silver layer

events.printSchema()
events.show(5)

 

# COMMAND ----------

# Matches the total from split_by_day.py: 8,829,315
events.count()

# COMMAND ----------

# Count Rows Per Event Type
events.groupBy("event_type").count().orderBy("count",ascending=False).show()

# COMMAND ----------

#Count rows per Brand; NULL is the Largest Group
events.groupBy("brand").count().orderBy("count", ascending= False).show()

# COMMAND ----------


