from datetime import datetime


def build_model_metadata(features, n_samples):
    return {
        "trained_at": datetime.utcnow(),
        "features": features,
        "n_samples": n_samples,
        "validity_days": 30,
    }
