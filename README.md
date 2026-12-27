```markdown
# Tabular Drift Monitor

Deterministic feature-drift monitoring and evaluation service for tabular ML pipelines. Computes binned Population Stability Index (PSI) across reference and current batches, enforces Pydantic output contracts, and gates CI/CD on configurable drift thresholds.

---

## Overview

Silent feature distribution shifts degrade production models long before accuracy drops are visible in dashboards. `tabular-drift-monitor` provides a reproducible, zero-external-service evaluation harness to:

- Validate feature drift reports with strict Pydantic schemas (`src/drift/schemas.py`).
- Compute binned PSI and classify per-feature status (`ok`, `warn`, `alert`) with safe zero/epsilon handling (`src/drift/metrics.py`).
- Run batch replay evaluations with JSON-configured CI gates (`evals/run_drift_eval.py`, `evals/thresholds.json`).
- Enforce linting (`ruff`), unit tests (`pytest`), and threshold checks in GitHub Actions (`.github/workflows/ci.yml`).

---

## Architecture

| Component | Responsibility |
| --- | --- |
| `src/drift/schemas.py` | Pydantic models (`FeatureDriftResult`, `DriftReport`) with bounds and status regex validation |
| `src/drift/metrics.py` | Equal-width binned PSI calculation (`compute_psi`) and multi-feature drift evaluator (`evaluate_drift`) |
| `tests/test_drift.py` | Unit tests covering zero-drift baselines and alert-triggering distribution shifts |
| `data/drift_batches.json` | Sample reference and current tabular feature batches (`amount`, `latency`) |
| `evals/thresholds.json` | CI gate thresholds (`max_psi`, `max_alerts`) |
| `evals/run_drift_eval.py` | CLI evaluation runner emitting JSON reports and exiting non-zero on gate breaches |
| `.github/workflows/ci.yml` | Automated Python 3.12 CI pipeline for `ruff`, `pytest`, and thresholded evals |

---

## Quickstart

```bash
git clone git@github.com:johnkennedyshankerannolla/tabular-drift-monitor.git
cd tabular-drift-monitor

python3.12 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -e ".[dev]"

```

---

## Running Checks & Evals

```bash
ruff check src tests evals
pytest -q
PYTHONPATH=. python evals/run_drift_eval.py --check-thresholds evals/thresholds.json

```

Example output:

```json
{
  "features": [
    { "feature": "amount", "psi": 0.13862943611198905, "status": "warn" },
    { "feature": "latency", "psi": 0.10986122886681093, "status": "warn" }
  ],
  "max_psi": 0.13862943611198905,
  "alerts": 0
}

```

---

## Drift Thresholds & CI Gates

Default evaluation thresholds in `evals/thresholds.json`:

* `max_psi`: `0.25` (fails CI if any feature exceeds the alert PSI ceiling)
* `max_alerts`: `0` (fails CI if any feature enters `alert` status)

Per-feature status buckets in `evaluate_drift`:

* `ok`: `PSI < 0.10`
* `warn`: `0.10 <= PSI < 0.25`
* `alert`: `PSI >= 0.25`

---

## Engineering Notes

* **Deterministic & offline:** Uses pure Python standard library math (`math.log`) and Pydantic v2 so CI runs fast without external services.
* **Edge-case safety:** Guards empty batches, constant distributions (`min == max`), and zero bin counts via epsilon clamping (`eps = 1e-6`).
* **Repo hygiene:** Keep `README.md` in sync locally after pasting on GitHub (`git pull --rebase`) so `origin/main` and your Mac stay aligned.

```

```
