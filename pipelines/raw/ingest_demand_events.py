from datetime import datetime
import pandas as pd


def ingest_demand_events(events_df):
    events_df = events_df.copy()
    events_df["ingestion_time"] = datetime.utcnow()

    return events_df
