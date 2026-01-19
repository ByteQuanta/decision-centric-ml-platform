import pandas as pd
from feature_store.definitions import FEATURE_DEFINITIONS


def materialize_offline_features(feature_df):
    required_features = FEATURE_DEFINITIONS.keys()
    return feature_df[list(required_features)]
