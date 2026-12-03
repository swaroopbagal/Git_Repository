# Playwright Python UI Automation

A beginner-friendly UI automation framework using **Python, Playwright, Pytest and the Page Object Model (POM)**.

## Application under test
[SauceDemo](https://www.saucedemo.com/) — a public demo e-commerce application.

## Coverage
- Valid and invalid login
- Product page visibility after login
- Add product to cart
- Verify cart contents
- Remove product from cart
- Logout

## Tech stack
- Python 3.10+
- Playwright
- Pytest
- Page Object Model
- GitHub Actions

## Project structure
```text
Playwright-Python-Automation/
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   └── cart_page.py
├── tests/
│   ├── test_login.py
│   └── test_cart.py
├── conftest.py
├── pytest.ini
└── requirements.txt

.github/workflows/playwright-ui-tests.yml
```

## Run locally
1. Create and activate a virtual environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```
3. Run tests:
   ```bash
   pytest
   ```

To see the browser while tests run:
```bash
pytest --headed
``

## Demo credentials
- Username: `standard_user`
- Password: `secret_sauce`

These are public demo credentials for SauceDemo, not personal credentials.

## Test reports
Pytest prints the test summary in the terminal. The GitHub Actions workflow runs the suite on pushes, pull requests and manual dispatch. Check the repository's **Actions** tab for the actual run result.

## Notes
This is a portfolio practice project against a public demo site. Test results should be described as verified only after a local or GitHub Actions run completes successfully.
