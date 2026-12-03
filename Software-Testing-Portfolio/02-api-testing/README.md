# Project 02: REST API Automation with Python

## Objective
Automate positive and negative checks against the public JSONPlaceholder demo API.

## Tech stack
- Python 3.10+
- pytest
- requests

## Setup
```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

## Run tests
```bash
pytest -v
```

## Coverage
- GET an existing post and validate status code and response fields.
- GET a non-existing post and validate the empty response behavior.
- GET a list of posts and validate response structure.
- POST a new post and validate the returned payload.

## Notes
JSONPlaceholder is a mock API. Its POST endpoint simulates creation and does not persist data. Public demo services can be rate-limited or unavailable; use an approved test environment for production-like practice.
