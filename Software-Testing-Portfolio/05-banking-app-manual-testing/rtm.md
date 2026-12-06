# Requirements Traceability Matrix (RTM)

| Requirement ID | Requirement | Covered by test cases |
|---|---|---|
| REQ-LOGIN-01 | User can sign in with valid credentials | TC_LOGIN_01 |
| REQ-LOGIN-02 | Invalid or missing credentials are rejected | TC_LOGIN_02, TC_LOGIN_03 |
| REQ-LOGIN-03 | Password is masked and user can log out | TC_LOGIN_04, TC_LOGIN_05 |
| REQ-DASH-01 | Dashboard shows account summary and formatted balance | TC_DASH_01, TC_DASH_02 |
| REQ-BEN-01 | User can add a valid beneficiary | TC_BEN_01 |
| REQ-BEN-02 | Beneficiary fields are validated and duplicates handled | TC_BEN_02, TC_BEN_03, TC_BEN_04 |
| REQ-TXN-01 | Valid transfer details proceed to review | TC_TXN_01 |
| REQ-TXN-02 | Invalid amounts and missing beneficiary are rejected | TC_TXN_02, TC_TXN_03, TC_TXN_05 |
| REQ-TXN-03 | Transfers above available balance are rejected | TC_TXN_04 |
| REQ-SESS-01 | Inactive sessions expire and protected pages stay protected | TC_SESS_01, TC_SESS_02 |

**Coverage note:** Each sample requirement maps to at least one test case. This is design-time traceability, not execution coverage.
