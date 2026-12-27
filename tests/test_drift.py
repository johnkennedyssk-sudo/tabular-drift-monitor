from src.drift.metrics import compute_psi, evaluate_drift


def test_identical_distributions_zero_drift():
    ref = [1.0, 2.0, 3.0, 4.0, 5.0] * 10
    assert compute_psi(ref, ref) == 0.0


def test_shifted_distribution_triggers_alert():
    reference = {"f1": [float(i % 5) for i in range(100)]}
    current = {"f1": [float(10 + (i % 5)) for i in range(100)]}
    report = evaluate_drift(reference, current)
    assert report.alerts == 1
    assert report.features[0].status == "alert"
