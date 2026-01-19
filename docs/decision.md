# Decision Definition

The system makes a single primary decision:

- REORDER inventory
- HOLD current stock
- DISCOUNT existing stock

The decision is based on:
- Predicted demand
- Current inventory level
- Data quality signals
- Model freshness

Prediction alone does not trigger action.
Only validated predictions that pass data quality and policy checks are allowed to influence decisions.
