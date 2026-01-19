from sklearn.metrics import mean_absolute_error


def evaluate_model(model, X, y):
    predictions = model.predict(X)
    mae = mean_absolute_error(y, predictions)

    return {
        "mae": mae,
    }
