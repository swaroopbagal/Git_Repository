# Manual Testing – E-commerce Test Documentation

## Project overview
A sample manual testing portfolio project for an e-commerce website. The scope covers account login, product search, product details, cart, checkout, order confirmation, and logout.

**Application under test:** https://www.saucedemo.com/ (public demo application)  
**Testing type:** Manual functional testing  
**Test design:** Positive, negative, boundary, UI, smoke, and regression scenarios  
**Status:** Test documentation prepared. Execute the cases on the demo application and record actual results before presenting them as executed.

## Scope
- Login and logout
- Product listing, sorting, and product details
- Add/remove items in cart
- Cart quantity and price display
- Checkout information validation
- Order overview and confirmation
- Basic UI and navigation checks

## Test environment
| Item | Details |
|---|---|
| Application | SauceDemo |
| Browser | Chrome (record exact version when executing) |
| OS | Windows 10/11 (record exact version) |
| Test type | Manual functional testing |
| Test data | Demo account documented on the application / instructor-provided credentials |

## Entry criteria
- Application is reachable.
- Test environment and test account are available.
- Required features are deployed.

## Exit criteria
- All planned test cases have an execution status.
- Critical/high defects are reported and retested.
- Test summary is reviewed.

## Test scenarios
| Scenario ID | Scenario |
|---|---|
| TS-01 | Verify login with valid credentials |
| TS-02 | Verify login validation for invalid/blank credentials |
| TS-03 | Verify product listing and product details |
| TS-04 | Verify product sorting |
| TS-05 | Verify adding and removing products from cart |
| TS-06 | Verify cart item name, quantity, and price |
| TS-07 | Verify checkout mandatory-field validation |
| TS-08 | Verify order overview and total calculation |
| TS-09 | Verify successful order placement |
| TS-10 | Verify logout and access restriction after logout |

## Detailed test cases
See [Test Cases](test-cases.md).

## Defect report template
See [Bug Report Template](bug-report-template.md).

## Execution tracker
See [Test Execution](test-execution.md). Do not mark a case Pass/Fail until it has actually been executed. Record evidence and build/browser details.

## Deliverables
- Test scenarios and detailed test cases
- Test execution tracker
- Defect report template
- Evidence screenshots captured during real execution

## Limitations
This is a practice project against a public demo website, not a production e-commerce system. Do not enter real personal or payment information.
