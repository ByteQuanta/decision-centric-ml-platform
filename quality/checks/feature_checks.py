def check_feature_ranges(df, feature, min_val, max_val):
    return df[feature].between(min_val, max_val).mean()


def check_quality_score(df):
    return (df["data_quality_score"] >= 0.95).mean()
