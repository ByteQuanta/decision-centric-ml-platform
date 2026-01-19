import pandas as pd


def build_daily_demand(events_df):
    df = events_df.copy()
    df["date"] = df["event_time"].dt.date

    daily = (
        df.groupby(["date", "product_id"])
        .agg(total_demand=("quantity", "sum"),
             record_count=("quantity", "count"))
        .reset_index()
    )

    expected_records = daily.groupby("date")["record_count"].transform("max")
    daily["data_completeness_ratio"] = daily["record_count"] / expected_records

    return daily
