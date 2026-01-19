def compute_quality_score(check_results, weights=None):
    if weights is None:
        weights = {k: 1.0 for k in check_results}

    total_weight = sum(weights.values())
    score = sum(check_results[k] * weights.get(k, 1.0) for k in check_results)

    return score / total_weight
