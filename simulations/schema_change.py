def simulate_schema_change(df):
    df = df.copy()
    df.rename(columns={"total_demand": "daily_volume"}, inplace=True)
    return df
