# E-Commerce Manual Testing | QA Test Documentation

A structured manual QA case study for an online shopping workflow using the public [SauceDemo](https://www.saucedemo.com/) training application. This project demonstrates test planning, scenario identification, detailed test-case design, execution tracking and defect documentation.

<p>
<img src="https://img.shields.io/badge/Manual%20QA-Functional%20Testing-34495E" alt="Manual QA"/>
<img src="https://img.shields.io/badge/Test%20Design-Positive%20%7C%20Negative-2D9CDB" alt="Test design"/>
<img src="https://img.shields.io/badge/Documentation-Execution%20%26%20Defects-6C5CE7" alt="Documentation"/>
</p>

## Project objective

Create clear, traceable and repeatable test documentation for a customer's e-commerce journey—from authentication and product discovery through cart management and checkout.

## Application and environment

| Item | Details |
|---|---|
| Application | SauceDemo public training application |
| URL | https://www.saucedemo.com/ |
| Test type | Manual functional testing |
| Browser | Chrome (record exact version during execution) |
| Operating system | Record actual OS/version during execution |
| Test data | Public demo credentials and synthetic checkout data |

Use only the public demo application and its permitted training data. Never enter real personal or payment information.

## Scope and coverage

- Login and logout validation
- Product listing, sorting and product details
- Add/remove products from cart
- Cart item name, quantity and price checks
- Checkout mandatory-field validation
- Order overview and total calculation
- Order confirmation and post-logout navigation

## Test design approach

The scenarios are designed to cover positive, negative, boundary, UI, smoke and regression checks. Each detailed case includes an identifier, scenario, steps, test data, expected result and priority.

## Test scenarios

| Scenario ID | Coverage |
|---|---|
| TS-01 | Login with valid credentials |
| TS-02 | Invalid and blank login credentials |
| TS-03 | Product listing and product details |
| TS-04 | Product sorting |
| TS-05 | Add and remove products from cart |
| TS-06 | Cart item details and quantity |
| TS-07 | Checkout mandatory-field validation |
| TS-08 | Order overview and total calculation |
| TS-09 | Successful order placement |
| TS-10 | Logout and protected-page navigation |

## Project deliverables

| Deliverable | What it demonstrates |
|---|---|
| [Detailed test cases](test-cases.md) | Test steps, data, expected results and priorities |
| [Execution tracker](test-execution.md) | Actual result, status, date, evidence and defect reference |
| [Defect report template](bug-report-template.md) | Reproducible issue documentation |

## Recommended QA execution workflow

1. Confirm the demo application is accessible.
2. Record the actual browser, operating system and test date.
3. Execute each test case using the documented steps and data.
4. Record the observed result and mark Pass, Fail or Blocked as appropriate.
5. Capture evidence for failures and create a defect only after reproducing the issue.
6. Retest fixes and perform relevant regression checks.
7. Prepare a concise test summary.

## Execution readiness

The test documentation is prepared for execution. The tracker uses **Not Run** until a case has been performed and its actual result recorded. This keeps the project evidence accurate and makes it easy for a reviewer to distinguish test design from completed execution.

## Entry and exit criteria

**Entry:** Application reachable, approved demo credentials available, and test environment recorded.

**Exit:** Planned cases have recorded outcomes, critical/high defects are reviewed and retested, and a test summary is prepared.

## Project limitations

This is a portfolio practice project against a public demo website, not a production e-commerce system. Application behavior may change over time. No production users or real payment data are involved.

## Author

**Swaroop Bagal** · MCA Graduate · C-DAC Certified  
[GitHub](https://github.com/swaroopbagal) · [LinkedIn](https://www.linkedin.com/in/swaroop-bagal/) · [Email](mailto:swaroopbagal06@gmail.com)
