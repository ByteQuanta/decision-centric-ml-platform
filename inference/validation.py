from datetime import datetime, timedelta


def is_model_valid(metadata):
    expiry = metadata["trained_at"] + timedelta(days=metadata["validity_days"])
    return datetime.utcnow() <= expiry


def is_feature_set_valid(feature_df):
    return not feature_df.isnull().any().any()
