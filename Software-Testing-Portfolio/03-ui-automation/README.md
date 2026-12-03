# Project 03: E-commerce UI Automation with Selenium

## Objective
Demonstrate browser automation for a demo shopping site using Selenium and pytest.

## Tech stack
- Python 3.10+
- Selenium 4
- pytest

## Setup
```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
pytest -v
```

The tests use the public SauceDemo practice site. The sample credentials are public demo credentials, not personal credentials. The site and its behavior may change.

## Coverage
- Successful login
- Invalid password error message
- Product listing visible after login
- Add a product to cart and verify cart badge
- Explicit waits and reusable browser fixture

## Good practices
- Use explicit waits rather than fixed sleeps.
- Keep test data and locators maintainable.
- Do not store real credentials in source control.
- Capture screenshots/logs when a test fails in a larger framework.
