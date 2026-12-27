import argparse
import json
import sys
from pathlib import Path

from src.drift.metrics import evaluate_drift


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-thresholds", type=Path)
    args = parser.parse_args()

    payload = json.loads(Path("data/drift_batches.json").read_text(encoding="utf-8"))
    report = evaluate_drift(payload["reference"], payload["current"])
    print(report.model_dump_json())

    if args.check_thresholds:
        gates = json.loads(args.check_thresholds.read_text(encoding="utf-8"))
        if report.max_psi > gates["max_psi"] or report.alerts > gates["max_alerts"]:
            sys.exit(1)


if __name__ == "__main__":
    main()
