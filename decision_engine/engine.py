from decision_engine.policies import (
    REORDER_THRESHOLD,
    DISCOUNT_THRESHOLD,
    MIN_QUALITY_SCORE,
)


def decide_action(
    predicted_demand,
    current_stock,
    data_quality_score,
):
    if data_quality_score < MIN_QUALITY_SCORE:
        return "NO_ACTION"

    if predicted_demand > current_stock * REORDER_THRESHOLD:
        return "REORDER"

    if predicted_demand < current_stock * DISCOUNT_THRESHOLD:
        return "DISCOUNT"

    return "HOLD"
