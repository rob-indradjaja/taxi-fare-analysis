from pyspark.sql.functions import col
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import GridSearchCV, KFold

def sample_and_hyperparameter_tuning_rf(df, feature_cols, target_col, param_grid):
    """
    Samples the data and performs hyperparameter tuning for a Random Forest model using GridSearchCV.

    Parameters:
    df (DataFrame): The DataFrame to be sampled and used for model training.
    feature_cols (list): List of feature columns used in the model.
    target_col (str): The target column for prediction.
    param_grid (dict): The hyperparameter grid to be searched.

    Returns:
    best_params (dict): The best hyperparameters found by GridSearchCV for the borough's model.
    """

    # Determine the number of rows to sample
    num_rows = df.count()
    if num_rows > 20000:
        df = df.sample(False, 20000 / num_rows, seed = 42)
    
    # Convert DataFrame to Pandas for scikit-learn
    df_pd = df.toPandas()
    
    X = df_pd[feature_cols]
    y = df_pd[target_col]
    
    # Define the model
    rf = RandomForestRegressor(random_state=42)
    
    
    # Set up GridSearchCV
    cv = KFold(n_splits=5, shuffle=True, random_state=42)
    grid_search = GridSearchCV(estimator=rf, param_grid=param_grid, cv=cv, 
                               scoring='neg_mean_squared_error', verbose=0, n_jobs=-1)
    
    # Perform grid search
    grid_search.fit(X, y)
    
    # Save best parameters to dictionary
    best_params = grid_search.best_params_
    
    # Print the best parameters and the corresponding RMSE
    print("Best Parameters:", grid_search.best_params_)
    best_rmse = np.sqrt(-grid_search.best_score_)
    print(f"Best RMSE (Cross-Validation): {best_rmse}")
    
    return best_params

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np

# Function to train and evaluate Random Forest with best hyperparameters
def train_evaluate_with_best_params(borough, borough_df, feature_cols, target_col, best_params):
    """
    Trains and evaluates a Random Forest model using the best hyperparameters on the provided DataFrame.

    Parameters:
    borough (str): The name of the borough.
    borough_df (DataFrame): The DataFrame for a specific borough.
    feature_cols (list): List of feature columns used in the model.
    target_col (str): The target column for prediction.
    best_params (dict): The best hyperparameters for the Random Forest model.

    Returns:
    avg_fares_df (DataFrame): DataFrame containing the average actual and predicted fares grouped by hour.
    """
    # Split the data by year (2022 for training, 2023 for testing)
    train_df = borough_df[borough_df['date'].dt.year == 2022]
    test_df = borough_df[borough_df['date'].dt.year == 2023]
    
    # Features and target for training
    X_train = train_df[feature_cols]
    y_train = train_df[target_col]
    
    # Features and target for testing
    X_test = test_df[feature_cols]
    y_test = test_df[target_col]

    # Define and train Random Forest Regressor with best parameters
    rf = RandomForestRegressor(**best_params, random_state=42)
    rf.fit(X_train, y_train)

    # Make predictions
    y_pred = rf.predict(X_test)

    # Evaluate the model
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    
    # Print performance metrics
    print(f"Performance for {borough} (Random Forest):")
    print(f"  RMSE: {rmse}")

    # Save results to DataFrame
    avg_fares_df = pd.DataFrame({
        "hour": X_test["hour"],
        "avg_actual_fare": y_test,
        "avg_predicted_fare": y_pred
    }).groupby("hour").mean().reset_index()
    
    return avg_fares_df