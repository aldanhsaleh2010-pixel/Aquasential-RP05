# Aquasential – QA Test Report

## 1. Tester Information

- **Tester:** Aljowharah Alrasheed
- **Role:** QA Tester and QA Engineer
- **Feature:** Boundary Cases and Special Rule
- **Test Type:** Functional Testing and Input Validation

## 2. Testing Objective

To verify the 300 cm danger boundary, the 3-second
safety delay rule, and the rejection of negative
waiting times.

## 3. Initial Test Results (Before Bug Fix)

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC1 | 300 cm, no adult | True | True | Pass |
| TC2 | 301 cm, no adult | False | False | Pass |
| TC3 | Raised barrier, no danger, 2 safe seconds | Raised | Raised | Pass |
| TC4 | Raised barrier, no danger, 3 safe seconds | Lowered | Lowered | Pass |
| TC5 | Negative waiting time (-1) | ValueError | ValueError not raised | Fail |

- Total test cases: 5
- Passed: 4
- Failed: 1
- Execution status: FAILED

## 4. Bug Documentation

**Issue #5: Negative safe time is accepted**

- **File:** rules.py
- **Function:** control_barrier()
- **Test Input:** control_barrier(False, True, -1)
- **Expected Result:** Raise ValueError.
- **Actual Result:** True was returned instead of raising ValueError.
- **Cause:** Missing validation for negative safe_seconds.
- **Fix:** Added validation to reject negative safe_seconds.
- **Status:** Fixed and closed through Pull Request #7.

## 5. Re-test Results (After Bug Fix)

Test command:

`python -m unittest test_special_rule -v`

| Test ID | Expected Result | Actual Result | Status |
|---|---|---|---|
| TC1 | True | True | Pass |
| TC2 | False | False | Pass |
| TC3 | Raised | Raised | Pass |
| TC4 | Lowered | Lowered | Pass |
| TC5 | ValueError | ValueError | Pass |

- Test methods executed: 3
- Total test cases: 5
- Passed: 5
- Failed: 0
- Execution status: OK

## 6. Conclusion

All five test cases passed after the bug fix.
The system correctly handles the 300 cm boundary,
the 3-second safety delay, and negative waiting times.
The previously reported bug has been resolved.
