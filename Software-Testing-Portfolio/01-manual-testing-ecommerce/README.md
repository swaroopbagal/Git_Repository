# Project 01: E-commerce Manual Testing

## Objective
Validate key shopping flows: login, product search, cart, checkout, and logout.

## Scope
- Functional and negative testing
- Input validation
- Cart quantity and price calculations
- Checkout mandatory-field validation
- Regression testing after defect fixes

## Test scenarios
1. Verify login with valid credentials.
2. Verify login with invalid password and unknown username.
3. Verify required-field validation on login.
4. Search for an existing and a non-existing product.
5. Add one product to the cart and verify its name and price.
6. Update cart quantity and verify the subtotal.
7. Remove a product from the cart.
8. Attempt checkout with missing mandatory information.
9. Complete checkout with valid details.
10. Logout and verify the session is ended.

## Sample detailed test case

| Field | Details |
|---|---|
| Test Case ID | TC_CART_001 |
| Title | Verify adding a product to the cart |
| Preconditions | User is logged in; product is available |
| Test data | Product: Backpack |
| Steps | 1. Open product listing. 2. Select Backpack. 3. Click Add to Cart. 4. Open cart. |
| Expected result | Backpack appears once in the cart with the correct name and price. |
| Priority | High |
| Type | Functional |

## Sample defect report
- **Bug ID:** BUG_CART_001
- **Title:** Cart count does not update after adding a product
- **Environment:** Chrome / Windows (record exact versions during execution)
- **Preconditions:** User is logged in and product listing is open
- **Steps:** Add an available product to the cart.
- **Expected:** Cart badge increases by one.
- **Actual:** Product is added but cart badge remains unchanged.
- **Severity:** Major (if cart contents are correct but badge is stale, reassess severity)
- **Priority:** High
- **Evidence:** Attach screenshot/video and console/network details where available.

## Execution note
These are designed test cases, not claims that a real application has been tested. Record actual results, environment, evidence, and status when executing them.
