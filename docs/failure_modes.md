# Known Failure Modes

The system explicitly considers the following failure scenarios:

1. Silent data corruption leads to inflated demand predictions
2. Schema changes break feature consistency
3. Backfilled data overwrites historical truth
4. Model remains active beyond its valid lifetime
5. Late-arriving data causes delayed decisions

Each failure mode is simulated and monitored within the system.
