"""Compare deterministic diagnoses with a labeled, synthetic fixture."""

from typing import Any

from resilience_lab.simulation import diagnose, observation_from_dict


HYPOTHESES = ("no anomaly detected", "high CPU usage", "process restart detected", "high memory usage")


def evaluate(data: object) -> dict[str, Any]:
    """Score exact hypothesis matches, rejecting the whole fixture on invalid input."""
    if not isinstance(data, list):
        raise ValueError("evaluation fixture must be an array")

    seen: set[str] = set()
    mismatches = []
    for index, case in enumerate(data, start=1):
        prefix = f"case {index}"
        if not isinstance(case, dict) or set(case) != {"id", "observation", "expected_hypothesis"}:
            raise ValueError(f"{prefix}: expected exactly id, observation and expected_hypothesis")
        case_id = case["id"]
        if not isinstance(case_id, str) or not case_id.strip():
            raise ValueError(f"{prefix}: id must be a non-empty string")
        if case_id in seen:
            raise ValueError(f"{prefix}: duplicate id")
        seen.add(case_id)
        expected = case["expected_hypothesis"]
        if expected not in HYPOTHESES:
            raise ValueError(f"{prefix}: expected_hypothesis must be one of {', '.join(HYPOTHESES)}")
        try:
            observation = observation_from_dict(case["observation"])
        except ValueError as error:
            raise ValueError(f"{prefix}: {error}") from error

        actual = diagnose(observation).hypothesis
        if actual != expected:
            mismatches.append({"id": case_id, "expected_hypothesis": expected, "actual_hypothesis": actual})

    return {"total": len(data), "correct": len(data) - len(mismatches),
            "incorrect": len(mismatches), "mismatches": mismatches}
