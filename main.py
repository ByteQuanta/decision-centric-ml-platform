import pandas as pd
from datetime import datetime, timedelta
import argparse

# -----------------------
# 1. CLI configuration
# -----------------------
def parse_args():
    parser = argparse.ArgumentParser(
        description="Decision-Centric ML Pipeline Runner"
    )

    parser.add_argument(
        "--current-stock",
        type=int,
        default=80,
        help="Current inventory level"
    )

    parser.add_argument(
        "--quality",
        type=float,
        default=1.0,
        help="Simulated data quality score (0-1)"
    )

    parser.add_argument(
        "--simulate-stale-model",
        action="store_true",
        help="Simulate expired model metadata"
    )

    return parser.parse_args()

# -----------------------
# 2. Mock raw data
# -----------------------
events = pd.DataFrame({
    "event_time": [
        datetime.utcnow() - timedelta(days=i)
        for i in range(35)
    ],
    "product_id": ["A"] * 35,
    "quantity": [10 + (i % 3) for i in range(35)],
    "source": ["web"] * 35,
})

# -----------------------
# 3. Raw ingestion
# -----------------------
from pipelines.raw.ingest_demand_events import ingest_demand_events

raw_events = ingest_demand_events(events)

# -----------------------
# 4. Curated aggregation
# -----------------------
from pipelines.curated.build_daily_demand import build_daily_demand

daily = build_daily_demand(raw_events)

# -----------------------
# 5. Feature engineering
# -----------------------
from pipelines.features.build_features import build_demand_features

features = build_demand_features(daily)

# -----------------------
# 6. Data quality scoring
# -----------------------
from quality.scoring import compute_quality_score

args = parse_args()

quality_score = compute_quality_score({
    "completeness": args.quality
})

features["data_quality_score"] = quality_score

# -----------------------
# 7. Feature store materialization
# -----------------------
from feature_store.materialize_offline import materialize_offline_features

feature_ready = features.dropna().copy()
training_data = materialize_offline_features(feature_ready)

# -----------------------
# 8. Model training
# -----------------------
training_data = training_data.assign(
    total_demand=feature_ready["total_demand"].values
)

from training.train_model import train_model

model, metadata = train_model(training_data)

if args.simulate_stale_model:
    metadata["trained_at"] = metadata["trained_at"] - timedelta(days=90)

# -----------------------
# 9. Inference
# -----------------------
from inference.predict import generate_predictions

predictions = generate_predictions(
    model=model,
    metadata=metadata,
    feature_df=training_data.drop(columns=["total_demand"]),
)

# -----------------------
# 10. Decision engine
# -----------------------
from decision_engine.engine import decide_action

current_stock = args.current_stock

action = decide_action(
    predicted_demand=predictions[0],
    current_stock=current_stock,
    data_quality_score=quality_score,
)

# -----------------------
# 11. Decision explanation
# -----------------------
from decision_engine.explanations import explain_decision

explain_decision(
    action=action,
    predicted_demand=predictions[0],
    current_stock=current_stock,
    quality_score=quality_score,
)

# -----------------------
# 12. Monitoring
# -----------------------
from monitoring.decision_monitoring import monitor_decision_distribution

monitor_decision_distribution([action])

print("\n✅ Pipeline execution completed successfully.")
