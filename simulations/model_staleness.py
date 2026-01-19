from datetime import datetime, timedelta


def simulate_stale_model(metadata):
    metadata = metadata.copy()
    metadata["trained_at"] = datetime.utcnow() - timedelta(days=90)
    return metadata
