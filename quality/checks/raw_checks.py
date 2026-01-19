def check_negative_quantities(df):
    return (df["quantity"] >= 0).mean()


def check_event_freshness(df, max_delay_hours):
    delay = (df["ingestion_time"] - df["event_time"]).dt.total_seconds() / 3600
    return (delay <= max_delay_hours).mean()
