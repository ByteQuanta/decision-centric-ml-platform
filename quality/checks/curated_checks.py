def check_completeness_ratio(df):
    return (df["data_completeness_ratio"] >= 0.9).mean()


def check_daily_volume_spikes(df, threshold=3.0):
    z_scores = (df["total_demand"] - df["total_demand"].mean()) / df["total_demand"].std()
    return (z_scores.abs() < threshold).mean()
