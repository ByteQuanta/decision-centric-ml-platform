import pandas as pd


def build_demand_features(daily_df):
    df = daily_df.copy()
    df = df.sort_values(["product_id", "date"])

    df["avg_7d_demand"] = (
        df.groupby("product_id")["total_demand"]
        .rolling(7)
        .mean()
        .reset_index(level=0, drop=True)
    )

    df["avg_30d_demand"] = (
        df.groupby("product_id")["total_demand"]
        .rolling(30)
        .mean()
        .reset_index(level=0, drop=True)
    )

    df["demand_trend"] = df["avg_7d_demand"] - df["avg_30d_demand"]

    return df
