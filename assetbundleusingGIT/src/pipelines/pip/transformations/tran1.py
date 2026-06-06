import dlt
@dlt.table
def trasnformed():
    return spark.range(10)