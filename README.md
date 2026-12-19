# Proactive Stalled-Package Alert

A synthetic-data-only prototype that evaluates whether a package meets a configurable no-valid-scan threshold (48 hours by default) and returns an eligibility decision with a reason code.

Delivered packages, packages already marked late, and previously alerted stalled episodes are excluded. The prototype does not use live tracking data or send notifications.

## Project files

- [Final deliverables 1–6](docs/)
- [Eligibility evaluator](src/stalled_package.py)
- [Automated tests](tests/test_stalled_package.py)
- [AI first drafts for Deliverables 2–6](ai-drafts/)
- [Original PR/FAQ draft](pr-faq-draft.md)
- [Decision and AI interaction log](notes.md)

## Run the tests

Recorded test environment: Python 3.12.3 and pytest 9.2.0. From the repository root, install the recorded pytest version if it is not already available, then run the suite.

```sh
py -m pip install pytest==9.2.0
py -m pytest --version
py -m pytest -v
```

If the Windows `py` launcher is unavailable, use `python` instead:

```sh
python -m pip install pytest==9.2.0
python -m pytest --version
python -m pytest -v
```

The evaluator itself uses only the Python standard library. The pinned pytest version matches the runner recorded for the initial automated run.
