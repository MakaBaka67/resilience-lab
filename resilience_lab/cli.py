"""Command-line entry point for the local simulator."""

import argparse
import json

from resilience_lab.simulation import SCENARIOS, run_scenario


def main() -> None:
    parser = argparse.ArgumentParser(description="Run a simulated service incident; no infrastructure is changed.")
    parser.add_argument("scenario", choices=sorted(SCENARIOS), help="synthetic scenario to inspect")
    args = parser.parse_args()
    print(json.dumps(run_scenario(args.scenario), indent=2))


if __name__ == "__main__":
    main()
