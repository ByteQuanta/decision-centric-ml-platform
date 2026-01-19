from datetime import datetime, timedelta


def monitor_model_freshness(metadata):
    expiry = metadata["trained_at"] + timedelta(days=metadata["validity_days"])
    days_left = (expiry - datetime.utcnow()).days

    return {
        "days_until_expiry": days_left,
        "status": "OK" if days_left > 5 else "STALE",
    }
