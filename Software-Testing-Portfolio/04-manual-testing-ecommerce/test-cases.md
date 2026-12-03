# Detailed Manual Test Cases

**Precondition:** SauceDemo is available and a valid demo account can be used. Replace sample data with the credentials provided by the demo site.

| TC ID | Scenario | Test steps | Test data | Expected result | Priority |
|---|---|---|---|---|---|
| TC-LOGIN-01 | Valid login | Open site; enter valid username/password; click Login | Valid demo credentials | User reaches Products page | High |
| TC-LOGIN-02 | Invalid password | Enter valid username and incorrect password; click Login | Incorrect password | Clear error is displayed; user remains on login page | High |
| TC-LOGIN-03 | Blank fields | Leave both fields blank; click Login | Blank | Required-field validation is displayed | Medium |
| TC-LOGIN-04 | Logout | Login; open menu; click Logout | Valid demo credentials | User returns to login page | High |
| TC-PROD-01 | Product listing | Login and inspect Products page | N/A | Products display with name, image, price, and action | High |
| TC-PROD-02 | Product details | Open a product | Any listed product | Correct product details page is displayed | Medium |
| TC-PROD-03 | Product sorting | Change sort option to price low-to-high | Price (low to high) | Products are sorted in ascending price order | Medium |
| TC-CART-01 | Add product | Click Add to cart on one product | One product | Cart badge increments and product is added | High |
| TC-CART-02 | Remove product | Add product; click Remove | One product | Product is removed and cart badge updates | High |
| TC-CART-03 | Cart contents | Add product; open cart | One product | Correct product name, price, and quantity are shown | High |
| TC-CHECKOUT-01 | Checkout with blank details | Add product; open cart; checkout; submit blank form | Blank fields | Required-field validation is shown | High |
| TC-CHECKOUT-02 | Checkout valid details | Add product; complete checkout form; continue | Valid test name/address data as required by demo | Checkout overview is displayed | High |
| TC-CHECKOUT-03 | Order total | Reach checkout overview | Cart with known item(s) | Item total, tax, and total are calculated correctly | High |
| TC-CHECKOUT-04 | Complete order | From overview, click Finish | Valid checkout flow | Order confirmation is displayed | High |
| TC-SESSION-01 | Back after logout | Logout; use browser Back | N/A | Protected page is not usable without login | Medium |

## Test case format
For each execution record: actual result, Pass/Fail/Blocked, executed by, date, browser/OS, and evidence filename. Raise a defect for any mismatch between expected and actual result.
