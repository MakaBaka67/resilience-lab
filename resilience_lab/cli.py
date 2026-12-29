"""Command-line entry point for the local simulator."""

import argparse
import json
from pathlib import Path

from resilience_lab.exercise import analyze_exercise
from resilience_lab.simulation import SCENARIOS, build_report, observation_from_dict, run_scenario


def main() -> None:
    parser = argparse.ArgumentParser(description="Run a simulated service incident; no infrastructure is changed.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--file", type=Path, help="path to a JSON observation")
    group.add_argument("--exercise", type=Path, help="path to an ordered JSON exercise")
    group.add_argument("--scenario", choices=sorted(SCENARIOS), help="synthetic scenario to inspect")
    args = parser.parse_args()
    path = args.file or args.exercise
    if path:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            report = analyze_exercise(data) if args.exercise else build_report(observation_from_dict(data))
        except (OSError, UnicodeError, ValueError) as error:
            parser.exit(2, f"error: {error}\n")
    else:
        report = run_scenario(args.scenario)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
