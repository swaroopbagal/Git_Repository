# Sample Bug Reports

These are illustrative examples for practicing defect documentation. They were not discovered in a live banking application.

## BUG-001 – Login accepts blank password (example)
- **Module:** Login
- **Severity:** Major
- **Priority:** High
- **Environment:** Chrome, Windows 11
- **Precondition:** User is on the login page.
- **Steps:** 1. Enter a valid dummy username. 2. Leave password blank. 3. Click Login.
- **Expected:** Login is blocked and a required-password message appears.
- **Example actual result:** Application proceeds to the next screen.
- **Status:** Example – Not verified

## BUG-002 – Negative transfer amount is accepted (example)
- **Module:** Fund Transfer
- **Severity:** Critical
- **Priority:** High
- **Environment:** Chrome, Windows 11
- **Precondition:** User is logged in with a fictional test account.
- **Steps:** 1. Open Fund Transfer. 2. Select a dummy beneficiary. 3. Enter -100. 4. Submit.
- **Expected:** Negative amount is rejected with a validation message.
- **Example actual result:** Form accepts the value and moves to review.
- **Status:** Example – Not verified

## Defect reporting checklist
Include title, module, environment, preconditions, numbered steps, expected result, actual result, severity, priority, status and evidence where available. Never attach real banking credentials or customer information.
