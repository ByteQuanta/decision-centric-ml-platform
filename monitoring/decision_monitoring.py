from collections import Counter


def monitor_decision_distribution(decisions):
    counts = Counter(decisions)
    total = sum(counts.values())

    distribution = {
        decision: count / total
        for decision, count in counts.items()
    }

    return {
        "distribution": distribution,
        "dominant_decision": max(distribution, key=distribution.get),
    }
