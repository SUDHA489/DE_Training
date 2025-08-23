# Databricks notebook source
# Databricks Bronze Layer Processing

from pyspark.sql.functions import col, sha2


key = ""


spark.conf.set(
    f"fs.azure.account.key.baluairlinestoragedev.dfs.core.windows.net",
    key
)

r_path = f"abfss://raw@baluairlinestoragedev.dfs.core.windows.net"
df_aircraft_raw   = spark.read.format("delta").load(f"{r_path}/aircraft")
df_passenger_raw  = spark.read.format("delta").load(f"{r_path}/passenger")
df_weather_raw    = spark.read.format("delta").load(f"{r_path}/weather")
df_crew_raw       = spark.read.format("delta").load(f"{r_path}/crew")


df_aircraft_bronze = (df_aircraft_raw.dropna(subset=["flight_id"]).dropDuplicates(["flight_id", "hour_of_day"]))


df_passenger_bronze = (df_passenger_raw
                       .dropna(subset=["booking_id", "flight_id"]) 
                       .dropDuplicates(["booking_id"])
                      .withColumn("passport_number_masked", sha2(col("passport_number"), 256))
                       .drop("passport_number"))


df_weather_bronze = (df_weather_raw
                     .dropna(subset=["weather_id", "flight_id"])
                     .dropDuplicates(["weather_id", "weather_day", "weather_hour"]))


df_crew_bronze = (df_crew_raw
                  .dropna(subset=["assignment_id", "flight_id"])
                  .dropDuplicates(["assignment_id", "assignment_day"]))


b_path = f"abfss://bronze@baluairlinestoragedev.dfs.core.windows.net"
(df_aircraft_bronze.write.format("delta")
                        .mode("overwrite")
                        .save(f"{b_path}/aircraft"))

(df_passenger_bronze.write.format("delta")
                         .mode("overwrite")
                         .save(f"{b_path}/passenger"))

(df_weather_bronze.write.format("delta")
                       .mode("overwrite")
                       .save(f"{b_path}/weather"))

(df_crew_bronze.write.format("delta")
                    .mode("overwrite")
                    .save(f"{b_path}/crew"))

print("Bronze processing completed successfully.")
