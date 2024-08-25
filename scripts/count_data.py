import pyspark.sql.functions as F
def count_missings(spark_df,sort=True):
    """
    Counts the number of missing values (nulls and NaNs) in each numeric column of the given Spark DataFrame.

    Parameters:
    - spark_df (pyspark.sql.DataFrame): The Spark DataFrame to check for missing values.
    - sort (bool): If True, the result will be sorted in descending order by the count of missing values.

    Returns:
    - pandas.DataFrame: A DataFrame with the count of missing values per column, sorted if specified.
      If there are no missing values, the function prints a message and returns None.
    """
    df = spark_df.select([F.count(F.when(F.isnan(c) | F.isnull(c), c)).alias(c) for (c,c_type) in spark_df.dtypes if c_type not in ('timestamp', 'string', 'date')]).toPandas()

    if len(df) == 0:
        print("There are no any missing values!")
        return None

    if sort:
        return df.rename(index={0: 'count'}).T.sort_values("count",ascending=False)

    return df

import pyspark.sql.functions as F
import pandas as pd

def count_negatives(spark_df, sort=True):
    """
    Counts the number of negative values in each numeric column of the given Spark DataFrame.

    Parameters:
    - spark_df (pyspark.sql.DataFrame): The Spark DataFrame to check for negative values.
    - sort (bool): If True, the result will be sorted in descending order by the count of negative values.

    Returns:
    - pandas.DataFrame: A DataFrame with the count of negative values per column, sorted if specified.
      If there are no negative values, the function prints a message and returns None.
    """
    
    # Count negative values
    negative_counts = spark_df.select([F.count(F.when(F.col(c) < 0, c)).alias(c) for (c, c_type) in spark_df.dtypes if c_type in ('int', 'float', 'double')])

    # Convert to pandas DataFrame
    negative_counts_df = negative_counts.toPandas()

    if negative_counts_df.empty:
        print("There are no negative values!")
        return None

    # Transpose and sort if required
    if sort:
        return negative_counts_df.T.sort_values(0, ascending=False).rename(columns={0: 'negative_count'})

    return negative_counts_df.T.rename(columns={0: 'negative_count'})