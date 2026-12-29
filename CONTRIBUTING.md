# Contributing

Thanks for helping make resilience exercises more accessible. Both first-time and experienced contributors are welcome.

## Start here

1. Browse the [open issues](https://github.com/yash12991/resilience-lab/issues). Look for `good first issue` or `help wanted`; comment on an issue before starting so maintainers can coordinate work.
2. Fork and clone the repository, then create a branch for one focused change.
3. Run `python3 -m unittest discover -s tests -v` from the project root. Python 3.10+ is required; no cluster or API key is needed.
4. Add or update tests, documentation and examples as appropriate. Run the tests again.
5. Open a pull request explaining the problem, solution and test results. Link the issue and respond to review feedback.

Please discuss substantial changes in an issue before implementation. The maintainer will coordinate assignments and review as availability permits; response times are not guaranteed.

## Guidelines

- Keep changes small and compatible with Python 3.10+. Avoid new dependencies without a clear reason.
- Never commit credentials, private incident data, or local environment files.
- Keep simulation and actual infrastructure operations clearly separated. Do not introduce live fault injection or remediation without a reviewed safety design.
- Treat others respectfully and follow the [code of conduct](CODE_OF_CONDUCT.md).
- By submitting a contribution, you agree that your contribution can be distributed under the repository's [MIT License](LICENSE).
