# Step 4: Define a function to train and evaluate a model for each borough
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.regression import LinearRegression

def train_and_evaluate_model(train_df, test_df):
    """
    Trains a Linear Regression model on the provided training DataFrame and evaluates it on the test DataFrame.

    Parameters:
    train_df (DataFrame): The training DataFrame.
    test_df (DataFrame): The test DataFrame.

    Returns:
    predictions_df_lr (DataFrame): The DataFrame containing predictions.
    lr_model (LinearRegressionModel): The trained Linear Regression model.
    """
    
    # Prepare the features for prediction
    feature_cols = ["log_avg_traffic", "hour", "day_of_week", "is_public_holiday_or_weekend", "is_peak_hour", "pulocationid", "month"]
    assembler = VectorAssembler(inputCols=feature_cols, outputCol="features")
    
    # Transform the training and testing data
    train_assembled_df = assembler.transform(train_df)
    test_assembled_df = assembler.transform(test_df)
    
    # Train the Linear Regression model
    lr = LinearRegression(featuresCol="features", labelCol="total_amount")
    lr_model = lr.fit(train_assembled_df)
    
    # Apply the model to generate predictions on test data
    predictions_df_lr = lr_model.transform(test_assembled_df)
    
    return predictions_df_lr, lr_model

