def simulate_low_quality_decision(
    predicted_demand,
    current_stock,
):
    low_quality_score = 0.5

    return {
        "predicted_demand": predicted_demand,
        "current_stock": current_stock,
        "data_quality_score": low_quality_score,
    }
