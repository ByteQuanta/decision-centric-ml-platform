from inference.validation import (
    is_model_valid,
    is_feature_set_valid,
)


def generate_predictions(model, metadata, feature_df):
    if not is_model_valid(metadata):
        raise ValueError("Model is no longer valid")

    if not is_feature_set_valid(feature_df):
        raise ValueError("Feature set is incomplete")

    predictions = model.predict(feature_df)
    return predictions

