# Decision-Centric ML Platform
> A production-oriented ML system that prioritizes safe business decisions over predictive accuracy.

This project demonstrates how to design a **production-minded, decision-centric machine learning system** where the primary objective is not prediction accuracy, but **reliable business decisions under imperfect data conditions**.

Unlike typical ML projects, this system explicitly models:
- Data unreliability
- Model staleness
- Decision safety
- Failure-aware behavior

---

## 🎯 Problem Statement

Inventory decisions are costly, irreversible, and often made using unreliable data.

The core problem addressed here is **not predicting demand**, but deciding:
- When to **REORDER**
- When to **DISCOUNT**
- When to **HOLD**
- And critically, when to **DO NOTHING**

Wrong decisions are often more expensive than missed opportunities.

---

## 🧠 Key Principle

> **Prediction is a signal. Decision is a commitment.**

This system is intentionally designed to **fail closed, not fail open**.

---

## 🏗️ System Architecture
```text
Raw Events
↓
Curated Aggregates
↓
Feature Store (single source of truth)
↓
Model Training & Validation
↓
Inference (prediction gating)
↓
Decision Engine (policy-driven)
↓
Monitoring & Simulations
```

Each layer protects downstream decisions from silent failure.

---

## 📂 Repository Structure

```text
decision-centric-ml-platform/
├── pipelines/          # Data ingestion & transformations
├── contracts/          # Data contracts & schemas
├── quality/            # Data quality scoring
├── feature_store/      # Feature definitions & materialization
├── training/           # Model training & evaluation
├── inference/          # Prediction validation
├── decision_engine/    # Business decision logic
├── monitoring/         # Data, model & decision monitoring
├── simulations/        # Failure & what-if simulations
└── docs/               # Design rationale & assumptions
```

---

## 🛡️ What Makes This System Different?
✅ Data Quality Is a Signal

Data quality is quantified and passed downstream as a feature.
Low-quality data blocks decisions instead of silently corrupting them.

✅ Model Freshness Is Enforced

Models have an explicit validity window.
Stale models are rejected at inference time.

✅ Decisions Are Observable

We monitor not just data and models, but decision distributions.

✅ Safe Failure Is Intentional

The system is designed to abstain from action when confidence is low.

---

## 🧪 Failure Simulations

This project includes intentional failure scenarios such as:

Silent data corruption

Schema changes

Model staleness

Low-quality decision blocking

The goal is not to show that the system always works,
but that it fails safely.

---

## 🚀 Intended Audience

This project is aimed at:

Data Engineers

ML Engineers

Analytics Engineers

Hiring managers evaluating system-level thinking

---

## 🧭 What I Would Improve in Production

Replace mock pipelines with orchestrated workflows (Airflow/Prefect)

Add alerting and dashboards

Introduce online feature serving

Integrate cost-aware decision optimization

---

## 📌 Final Note

This project prioritizes decision integrity over model performance.

Accuracy can be improved later.
Bad decisions cannot be undone.

---

## ▶️ How to Run

```bash
conda activate decision-ml
python main.py
```

Expected output:
✅ Pipeline execution completed successfully.

---

## ▶️ How to Run (CLI Examples)
You can control key decision inputs directly from the command line.

Run with lower inventory
```bash
python main.py --current-stock 40
```

This simulates a scenario where available inventory is constrained.
The decision engine evaluates predicted demand against the lower stock level
and may produce a more conservative or proactive action.

This demonstrates how business context is injected at runtime,
without retraining models or changing pipelines.

---

## 🧪 Failure Simulations

This system is intentionally designed to fail safely.

### 1️⃣ Stale Model Rejection

Simulate an expired model:

```bash
python main.py --simulate-stale-model
```

Expected behavior:
ValueError: Model is no longer valid

The system refuses to generate predictions when the model is stale,
preventing unsafe decisions.

This is a deliberate design choice.

---