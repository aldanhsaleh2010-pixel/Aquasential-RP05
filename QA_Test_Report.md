# Aquasential – QA Test Report

## 1. Tester Information
- **Tester:** Aljowharah Alrasheed
- **Role:** QA Tester
- **Feature:** Special Rule (3-Second Delay)
- **Test Type:** Functional Testing

## 2. Testing Objective
To verify that the barrier follows the 3-second waiting rule before lowering.

## 3. Test Results

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC3 | Safe for 0 seconds | Raised | Raised | Pass |
| TC4 | Safe for 2 seconds | Raised | Raised | Pass |
| TC5 | Safe for 3 seconds | Lowered | Lowered | Pass |
| TC6 | Safe for 4 seconds | Lowered | Lowered | Pass |
| TC7 | Danger present, barrier raised | Raised | Raised | Pass |
| TC8 | Danger present, barrier lowered | Raised | Raised | Pass |

## 4. Test Execution
Command:
`python -m unittest test_special_rule -v`

- Test methods executed: 1
- Test cases covered: 6
- Passed: 6
- Failed: 0
- Execution status: OK

## 5. Bug Documentation
No bugs were detected in the tested cases.

## 6. Conclusion
All six special rule test cases passed successfully. The system behaved as expected in the tested scenarios.
