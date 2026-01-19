def monitor_data_quality(quality_scores, threshold=0.95):
    below_threshold = (quality_scores < threshold).mean()

    return {
        "below_quality_ratio": below_threshold,
        "status": "OK" if below_threshold < 0.1 else "DEGRADED",
    }
