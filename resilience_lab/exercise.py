"""Analyze a recorded, synthetic exercise without changing infrastructure."""

from dataclasses import asdict
from datetime import datetime
from typing import Any

from resilience_lab.simulation import diagnose, observation_from_dict


def analyze_exercise(data: object) -> dict[str, Any]:
    """Validate and analyze an ordered sequence of observations.

    Recovery reflects the supplied samples only; no action or causation is inferred.
    """
    if not isinstance(data, dict) or set(data) != {"name", "samples"}:
        raise ValueError("exercise must contain exactly name and samples")
    name = data["name"]
    if not isinstance(name, str) or not name.strip() or len(name) > 100:
        raise ValueError("name must be a non-empty string of at most 100 characters")
    samples = data["samples"]
    if not isinstance(samples, list) or not 1 <= len(samples) <= 1000:
        raise ValueError("samples must be an array containing 1 to 1000 entries")

    timeline: list[dict[str, Any]] = []
    previous_time: datetime | None = None
    service: str | None = None
    for index, sample in enumerate(samples):
        prefix = f"sample {index + 1}"
        if not isinstance(sample, dict) or set(sample) != {"timestamp", "observation"}:
            raise ValueError(f"{prefix}: expected timestamp and observation")
        timestamp = sample["timestamp"]
        if not isinstance(timestamp, str):
            raise ValueError(f"{prefix}: timestamp must be an ISO 8601 string with timezone")
        try:
            instant = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
        except ValueError as error:
            raise ValueError(f"{prefix}: timestamp must be an ISO 8601 string with timezone") from error
        if instant.utcoffset() is None:
            raise ValueError(f"{prefix}: timestamp must include a timezone")
        if previous_time is not None and instant <= previous_time:
            raise ValueError(f"{prefix}: timestamps must be strictly increasing")
        try:
            observation = observation_from_dict(sample["observation"])
        except ValueError as error:
            raise ValueError(f"{prefix}: {error}") from error
        if service is not None and observation.service != service:
            raise ValueError(f"{prefix}: all observations must refer to the same service")
        service = observation.service
        previous_time = instant
        diagnosis = diagnose(observation)
        timeline.append({"timestamp": timestamp, "observation": asdict(observation),
                         "diagnosis": asdict(diagnosis)})

    detected = any(item["diagnosis"]["hypothesis"] != "no anomaly detected" for item in timeline)
    final_healthy = timeline[-1]["diagnosis"]["hypothesis"] == "no anomaly detected"
    outcome = "no_anomaly" if not detected else "recovered" if final_healthy else "unresolved"
    return {"mode": "simulation", "exercise": name, "service": service, "outcome": outcome,
            "timeline": timeline, "actions_executed": [],
            "limitations": ["Outcome reflects supplied samples only; no remediation or causation is verified."]}
