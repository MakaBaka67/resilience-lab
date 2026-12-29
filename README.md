# Resilience Lab

A local-first open-source lab for exploring service failures and practicing evidence-based incident investigation. It turns synthetic observations into explainable reports without touching infrastructure.

> **Early-stage project:** the CLI currently analyzes a single observation using illustrative rules. Kubernetes fault injection, real telemetry, AI diagnosis, dashboards and remediation are **not implemented**. This is an educational project, not a production incident-response tool.

## Problem and objectives

Distributed systems produce overlapping signals, making incidents hard to investigate and compare. Resilience Lab aims to make failure exercises reproducible, diagnoses explainable, and contributions approachable. Its long-term goal is to evaluate deterministic and AI-assisted approaches using labeled evidence, while keeping disruptive actions explicitly isolated and controlled.

## Quick start

Requires Python 3.10 or newer. The CLI and tests use only the Python standard library; no cluster, cloud account, API key, or package installation is required.

```sh
git clone https://github.com/yash12991/resilience-lab.git
cd resilience-lab
python3 -m resilience_lab.cli --scenario high-cpu
python3 -m resilience_lab.cli --file examples/high-cpu.json
python3 -m unittest discover -s tests -v
```

Built-in scenarios: `healthy`, `process-restarts`, `high-cpu`, and `high-memory`. The file input accepts one JSON object with exactly these fields:

```json
{
  "service": "checkout",
  "restart_count": 0,
  "cpu_percent": 95,
  "memory_percent": 40
}
```

`service` must be a non-empty string of at most 100 characters. Counts are non-negative integers; percentages are integers between 0 and 100. The output is JSON. For the example above, the diagnosis includes:

```json
{
  "hypothesis": "high CPU usage",
  "evidence": ["CPU at or above 90%"],
  "recommended_action": "investigate CPU usage"
}
```

The report also includes the input observation, `mode`, `scenario` and an empty `actions_executed` list. A file-based report uses a null scenario. Recommendations are advisory only; no actions are executed. Rules prioritize memory, then restarts, then CPU. These thresholds are illustrative, not validated root-cause analysis.

## How it works

```text
Built-in scenario or JSON file
             |
     Validate observation
             |
    Apply deterministic rules
             |
      JSON advisory report
```

**Tech stack:** Python 3.10+, Python standard library and GitHub Actions. Planned integrations will be proposed and reviewed separately.

## Contribute

Pick a task from the [open issues](https://github.com/yash12991/resilience-lab/issues), read [CONTRIBUTING.md](CONTRIBUTING.md), and follow the [code of conduct](CODE_OF_CONDUCT.md). The [roadmap](docs/ROADMAP.md) distinguishes future ideas from what works today.

## Safety

The current CLI processes provided observations locally and does not connect to infrastructure. Use synthetic or appropriately sanitized data; do not commit private incident records or secrets. Future integrations must default to simulation and require explicit authorization, isolated targets, least-privilege access and stop controls before disruptive operations. See [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE).
