import matplotlib.pyplot as plt
import pandas as pd
from pyspark.sql import functions as F
from pyspark.ml.evaluation import RegressionEvaluator

def evaluate_and_plot(borough, predictions_df):
    """
    Evaluates the LR model's performance and plots the average actual vs. predicted fares by hour for a given borough.

    Parameters:
    borough (str): The name of the borough being evaluated.
    predictions_df (DataFrame): The DataFrame containing the actual and predicted fare amounts.

    Returns:
    None
    """
    
    # Calculate performance metrics
    evaluator = RegressionEvaluator(labelCol="total_amount", predictionCol="prediction")
    rmse = evaluator.evaluate(predictions_df, {evaluator.metricName: "rmse"})
    
    print(f"Performance for {borough}:")
    print(f"  RMSE: {rmse}")
    
    # Calculate average actual and predicted fares for each hour
    avg_fares_df = predictions_df.groupBy("hour") \
        .agg(
            F.avg("total_amount").alias("avg_actual_fare"),
            F.avg("prediction").alias("avg_predicted_fare")
        ) \
        .orderBy("hour")
    
    # Convert to Pandas DataFrame for plotting
    avg_fares_pd = avg_fares_df.toPandas()
    
    # Plotting
    plt.figure(figsize=(6, 4))
    
    # Plot actual fares
    plt.plot(avg_fares_pd["hour"], avg_fares_pd["avg_actual_fare"], marker='o', linestyle='-', label='Actual Fare')
    
    # Plot predicted fares
    plt.plot(avg_fares_pd["hour"], avg_fares_pd["avg_predicted_fare"], marker='x', linestyle='--', label='Predicted Fare')
    
    plt.title(f'Average Actual vs Predicted Fares by Hour for {borough} (LR)')
    plt.xlabel('Hour of Day')
    plt.ylabel('Average Fare')
    plt.legend()
    plt.grid(True)
    
    # Save the plot
    plt.savefig(f'../plots/{borough}_lr_actual_vs_predicted.png', bbox_inches='tight')
    plt.show()
    
    
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Function to evaluate the model and plot the graph for each borough
def evaluate_and_plot_rf(borough, avg_fares_df):
    """
    Evaluates and plots the average actual vs. predicted fares by hour for a given borough using a Random Forest model.

    Parameters:
    borough (str): The name of the borough being evaluated.
    avg_fares_df (DataFrame): The DataFrame containing the average actual and predicted fare amounts.

    Returns:
    None
    """
    # Plotting
    plt.figure(figsize=(6, 4))
    
    # Plot actual fares
    plt.plot(avg_fares_df["hour"], avg_fares_df["avg_actual_fare"], marker='o', linestyle='-', label='Actual Fare')
    
    # Plot predicted fares
    plt.plot(avg_fares_df["hour"], avg_fares_df["avg_predicted_fare"], marker='x', linestyle='--', label='Predicted Fare')
    
    plt.title(f'Average Actual vs Predicted Fares by Hour for {borough} (RF)')
    plt.xlabel('Hour of Day')
    plt.ylabel('Average Fare')
    plt.legend()
    plt.grid(True)
    
    # Save the plot
    plt.savefig(f'../plots/{borough}_rf_actual_vs_predicted.png', bbox_inches='tight')
    
    plt.show()