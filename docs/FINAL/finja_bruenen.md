# Finja Bruenen — Team 13

## 1. My Part

I built R-1 support for the syllabus scanner so it recognizes ISO, numeric, abbreviated-month, and full-month exam dates and normalizes them to `YYYY-MM-DD`. Invalid or impossible dates are skipped instead of being presented as possible exams. Issue: [R-01](https://github.com/mverhagen5795-tech/Syllabus-Calender/commit/ecf4154)

## 2. My Code

- [R-1 implementation commit](https://github.com/mverhagen5795-tech/Syllabus-Calender/commit/ecf4154)
- [Previously merged PR](https://github.com/mverhagen5795-tech/Syllabus-Calender/pull/16)

## 3. My Tests

### Acceptance Criterion 1

**Criterion:** Common syllabus date formats are normalized to `YYYY-MM-DD`.

Test: [test_syllabus_scanner_normalizes_common_date_formats](../../test_app.py)

![Test before](screenshots/finja_bruenen_test_before.png)

![Test after](screenshots/finja_bruenen_test_after.png)

### Acceptance Criterion 2

**Criterion:** Impossible exam dates are rejected rather than offered as possible exams.

Test: [test_invalid_date_is_rejected](../../test_app.py)

This test verifies that an impossible date is rejected before it can be saved.

![Test before](screenshots/finja_bruenen_test_before.png)

![Test after](screenshots/finja_bruenen_test_after.png)

## 4. Full Suite

![Full test suite](screenshots/finja_bruenen_full_suite.png)

Failing tests: None.

## 5. My Risk

**Risk ID:** R-01

**Did the trigger fire?** No. Tests did not find valid exam dates being missed or impossible dates being accepted.

**What I did:** I added date-format normalization and validation to the scanner and added tests for common and impossible date formats.

**Final status:** Closed

## 6. AI Disclosure

VSCode Copilot helped finding the affected code and test the R-1 scanner changes and initially prepare this report.
