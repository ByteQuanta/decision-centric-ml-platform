# Feature Store

This feature store enforces a single source of truth for all model features.

The same feature definitions are used for:
- Offline training
- Online inference
- Backfills and replays

This prevents training-serving skew and preserves decision integrity.
