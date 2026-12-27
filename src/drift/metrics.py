import math

from src.drift.schemas import DriftReport, FeatureDriftResult


def compute_psi(
    expected: list[float],
    actual: list[float],
    bins: int = 5,
    eps: float = 1e-6,
) -> float:
    if not expected or not actual:
        return 0.0
    low = min(min(expected), min(actual))
    high = max(max(expected), max(actual))
    if low == high:
        return 0.0

    width = (high - low) / bins
    exp_counts = [0] * bins
    act_counts = [0] * bins

    for v in expected:
        idx = min(bins - 1, max(0, int((v - low) / width)))
        exp_counts[idx] += 1
    for v in actual:
        idx = min(bins - 1, max(0, int((v - low) / width)))
        act_counts[idx] += 1

    n_exp = len(expected)
    n_act = len(actual)
    psi = 0.0
    for e_c, a_c in zip(exp_counts, act_counts):
        e_p = max(eps, e_c / n_exp)
        a_p = max(eps, a_c / n_act)
        psi += (a_p - e_p) * math.log(a_p / e_p)
    return max(0.0, float(psi))


def evaluate_drift(
    reference: dict[str, list[float]],
    current: dict[str, list[float]],
    warn_threshold: float = 0.1,
    alert_threshold: float = 0.25,
) -> DriftReport:
    results: list[FeatureDriftResult] = []
    for feature, ref_vals in reference.items():
        cur_vals = current.get(feature, [])
        psi = compute_psi(ref_vals, cur_vals)
        if psi >= alert_threshold:
            status = "alert"
        elif psi >= warn_threshold:
            status = "warn"
        else:
            status = "ok"
        results.append(FeatureDriftResult(feature=feature, psi=psi, status=status))

    max_psi = max((r.psi for r in results), default=0.0)
    alerts = sum(1 for r in results if r.status == "alert")
    return DriftReport(features=results, max_psi=max_psi, alerts=alerts)
