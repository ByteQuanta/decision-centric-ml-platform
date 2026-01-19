FEATURE_DEFINITIONS = {
    "avg_7d_demand": {
        "source": "daily_demand",
        "description": "7-day rolling average of total demand",
    },
    "avg_30d_demand": {
        "source": "daily_demand",
        "description": "30-day rolling average of total demand",
    },
    "demand_trend": {
        "source": "daily_demand",
        "description": "Short-term vs long-term demand difference",
    },
    "data_quality_score": {
        "source": "quality_layer",
        "description": "Aggregated data quality signal",
    },
}
