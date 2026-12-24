# Campus Event Registration

A modular Python command-line prototype for the CSE325 Software Construction and Development laboratory final.

## Features
- Add an event (admin menu option)
- List available events and registration counts
- Register a student
- Cancel a registration
- Validate empty names, event IDs, duplicate registrations, and event capacity

## Requirements
- Python 3.13 or newer
- Dependencies in `requirements.txt`

## Run
```bash
python -m pip install -r requirements.txt
python main.py
```

## Test and coverage
```bash
pytest
pytest --cov=campus_event --cov-report=term-missing
```

## Project structure
- `campus_event/models.py`: Event data model and validation
- `campus_event/service.py`: registration business rules
- `campus_event/cli.py`: command-line interface
- `tests/test_events.py`: automated tests
- `.github/workflows/tests.yml`: GitHub Actions CI workflow

## Design decision
The project uses separation of concerns: the `Event` model stores event data, `EventService` enforces business rules, and `cli.py` handles user interaction. The service is the single place where registration rules are enforced.

## Limitations
Data is stored in memory and is lost when the program exits. The CLI's “admin” option is a prototype menu option, not an authenticated administrator account. This is intentionally a small lab prototype, not a production registration platform.
