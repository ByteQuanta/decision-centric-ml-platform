# Data Pipelines

Pipelines move data through three explicit stages:
1. Raw ingestion
2. Curated aggregation
3. Feature construction

Each stage preserves historical truth by being append-only.
Data is never overwritten; corrections are versioned.
