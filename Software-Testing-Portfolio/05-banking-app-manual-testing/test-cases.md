# Test Scenarios and Test Cases

Use fictional values only. Expected results are based on the sample requirements for this exercise.

| ID | Scenario | Test steps / input | Expected result | Priority |
|---|---|---|---|---|
| TC_LOGIN_01 | Login with valid credentials | Enter valid dummy username and password; click Login | Account dashboard opens | High |
| TC_LOGIN_02 | Invalid password | Enter valid dummy username and wrong password | Error appears; dashboard is not shown | High |
| TC_LOGIN_03 | Blank login fields | Leave both fields blank; click Login | Required-field validation appears | High |
| TC_LOGIN_04 | Password masking | Type a password | Password is masked by default | Medium |
| TC_LOGIN_05 | Logout | Login and click Logout | Session ends and login page appears | High |
| TC_DASH_01 | View account summary | Login and open dashboard | Account details and masked account number display correctly | High |
| TC_DASH_02 | Balance formatting | View account balance | Currency symbol and decimal formatting are correct | Medium |
| TC_BEN_01 | Add valid beneficiary | Enter dummy name, account number and IFSC; save | Beneficiary is saved and confirmation appears | High |
| TC_BEN_02 | Missing beneficiary name | Leave name blank and submit | Required-field validation appears | Medium |
| TC_BEN_03 | Invalid IFSC | Enter invalid IFSC format | Validation appears; beneficiary is not saved | Medium |
| TC_BEN_04 | Duplicate beneficiary | Add same dummy beneficiary twice | Duplicate is prevented or warning appears | Medium |
| TC_TXN_01 | Valid transfer details | Select beneficiary, enter valid dummy amount and submit | Review/confirmation step appears before transfer | Critical |
| TC_TXN_02 | Zero transfer amount | Enter 0 and submit | Amount validation appears | High |
| TC_TXN_03 | Negative transfer amount | Enter -100 and submit | Negative amount is rejected | High |
| TC_TXN_04 | Amount above balance | Enter amount greater than sample available balance | Insufficient-balance message appears; transfer is not processed | Critical |
| TC_TXN_05 | Beneficiary not selected | Leave beneficiary unselected and submit | Required selection validation appears | High |
| TC_SESS_01 | Session timeout | Remain inactive beyond configured timeout | User is logged out and asked to sign in again | High |
| TC_SESS_02 | Back button after logout | Logout, then press browser Back | Protected account information remains inaccessible | High |

## Exploratory checks
- Verify error messages are readable and associated with the correct fields.
- Check keyboard navigation and tab order.
- Check layout at desktop and mobile viewport sizes.
- Verify sensitive account numbers are masked.
- Refresh during form entry and verify safe, clear behavior.
