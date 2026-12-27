# Tabular Drift Monitor

Deterministic feature-drift evaluator computing Population Stability Index (PSI) across tabular reference and current batches with CI threshold gates.

---

## Architecture

- src/drift/schemas.py: Pydantic models for feature drift results and batch reports.
- src/drift/metrics.py: Binned PSI computation and multi-feature drift evaluation.
- evals/run_drift_eval.py: Batch evaluator enforcing thresholds from evals/thresholds.json.

---

## Quickstart

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
ruff check src tests evals
pytest -q
PYTHONPATH=. python evals/run_drift_eval.py --check-thresholds evals/thresholds.json
```
