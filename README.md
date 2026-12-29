# Resilience Lab

A local-first, open-source lab for practicing incident investigation and exploring how services respond to failures. Start with safe simulated observations; help build toward reproducible experiments and evidence-based diagnosis.

> **Project status: early foundation.** The current version is a small deterministic simulator. It does not connect to Kubernetes, inject faults, use AI, monitor live systems, or execute remediation. It is not production-ready.

## Why this project?

Investigating distributed systems is hard: a symptom is not necessarily a root cause, and a successful command does not guarantee recovery. Resilience Lab aims to make that investigation repeatable, explainable, and approachable for contributors.

## Try it locally

Requires Python 3.10 or newer; the simulator and tests use only the standard library. From the repository root:

```sh
python3 -m resilience_lab.cli high-cpu
python3 -m unittest discover -s tests -v
```

Available scenarios: `healthy`, `process-restarts`, `high-cpu`, and `high-memory`. The command outputs JSON containing synthetic observations, a rule-based hypothesis and a recommendation. No recommendation is executed. The thresholds are illustrative, not operational guidance or validated root-cause analysis.

## Where we want to go

- Structured, versioned incident and experiment records and reproducible replay.
- More scenarios, explicit failure labels, baseline comparisons and evaluation tools.
- An optional local Kubernetes sandbox and observability integrations behind explicit safety boundaries.
- An optional AI-assisted investigation interface that cites evidence and is evaluated against deterministic baselines. AI must not execute infrastructure actions.
- A contributor-friendly dashboard and clear incident timelines.

These are ideas for future contributions, not completed features. See [the roadmap](docs/ROADMAP.md) and [contribution guide](CONTRIBUTING.md).

## Safety

Today all data is synthetic and no infrastructure is touched. Future integrations must default to simulation and require explicit authorization, isolation, scoped permissions, and a documented stop mechanism before any disruptive operation. Never run an experiment against a system without its owner's permission. See [security](SECURITY.md).

## Contributing and license

Contributions are welcome: start with [CONTRIBUTING.md](CONTRIBUTING.md). This independently written project is licensed under the [MIT License](LICENSE).
