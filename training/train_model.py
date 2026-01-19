import pandas as pd
from sklearn.linear_model import LinearRegression
from datetime import datetime


def train_model(df: pd.DataFrame):
    if df.isna().any().any():
        raise ValueError(
            "Training data contains NaN features. "
            "Feature window is not ready for training."
        )

    X = df.drop(columns=["total_demand"])
    y = df["total_demand"]

    model = LinearRegression()
    model.fit(X, y)

    metadata = {
        "trained_at": datetime.utcnow(),
        "validity_days": 30,
        "feature_columns": list(X.columns),
    }

    return model, metadata

