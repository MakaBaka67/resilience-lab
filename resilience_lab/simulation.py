"""A deterministic, in-memory incident exercise with no external effects."""

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class Observation:
    service: str
    restart_count: int
    cpu_percent: int
    memory_percent: int


@dataclass(frozen=True)
class Diagnosis:
    hypothesis: str
    evidence: tuple[str, ...]
    recommended_action: str


SCENARIOS = {
    "healthy": Observation("checkout", 0, 30, 45),
    "process-restarts": Observation("checkout", 3, 30, 45),
    "high-cpu": Observation("checkout", 0, 95, 45),
    "high-memory": Observation("checkout", 0, 30, 96),
}


def diagnose(observation: Observation) -> Diagnosis:
    """Summarize a sample using transparent rules, without taking action."""
    if observation.memory_percent >= 90:
        return Diagnosis("high memory usage", ("memory at or above 90%",), "investigate memory usage")
    if observation.restart_count > 0:
        return Diagnosis("process restart detected", ("restart count is greater than zero",), "inspect restart cause")
    if observation.cpu_percent >= 90:
        return Diagnosis("high CPU usage", ("CPU at or above 90%",), "investigate CPU usage")
    return Diagnosis("no anomaly detected", (), "continue monitoring")


def run_scenario(name: str) -> dict[str, Any]:
    """Return an incident report from a named synthetic observation."""
    observation = SCENARIOS[name]
    return {
        "mode": "simulation",
        "scenario": name,
        "observation": asdict(observation),
        "diagnosis": asdict(diagnose(observation)),
        "actions_executed": [],
    }
