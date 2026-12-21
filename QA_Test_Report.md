# Aquasential – QA Test Report

## 1. Tester Information
- **Tester:** Aljowharah Alrasheed
- **Role:** QA Engineer
- **Feature:** Boundary Cases and Special Rule
- **Test Type:** Functional Testing and Input Validation

## 2. Testing Objective
To verify boundary conditions, the special 3-second delay rule, and the handling of invalid negative waiting times.

## 3. Test Results

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC1 | Distance = 300 cm | True | True | Pass |
| TC2 | Distance = 301 cm | False | False | Pass |
| TC3 | Safe for 2 seconds | Raised | Raised | Pass |
| TC4 | Safe for 3 seconds | Lowered | Lowered | Pass |
| TC5 | Negative waiting time (-1) | Raise ValueError | ValueError not raised | Fail |

## 4. Test Execution

Command:
`python -m unittest test_special_rule -v`

- Test methods executed: 3
- Total individual checks: 5
- Passed: 4
- Failed: 1
- Execution status: FAILED

## 5. Bug Documentation

**Issue #5: Negative safe time is accepted**

- **File:** rules.py
- **Function:** control_barrier()
- **Test Input:** control_barrier(False, True, -1)
- **Expected Result:** Raise ValueError.
- **Actual Result:** ValueError was not raised.

The function accepts a negative waiting time without validating the input.

## 6. Conclusion

The boundary tests and special rule tests passed successfully. However, the invalid negative waiting time test failed because the function does not reject negative values.

Bug documented in GitHub Issue #5 for the development team to fix.

The QA testing phase identified one input validation bug.