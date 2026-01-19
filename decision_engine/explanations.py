def explain_decision(action, predicted_demand, current_stock, quality_score):
    return {
        "action": action,
        "predicted_demand": predicted_demand,
        "current_stock": current_stock,
        "data_quality_score": quality_score,
        "rationale": _build_rationale(action, predicted_demand, current_stock, quality_score),
    }


def _build_rationale(action, predicted_demand, current_stock, quality_score):
    if quality_score < 0.95:
        return "Decision blocked due to insufficient data quality."

    if action == "REORDER":
        return "Predicted demand significantly exceeds current stock."

    if action == "DISCOUNT":
        return "Predicted demand is significantly lower than available inventory."

    return "Predicted demand is within acceptable stock bounds."

