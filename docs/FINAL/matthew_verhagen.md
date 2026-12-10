# Matthew Verhagen

## 1. My Part

I built a syllabus scanner that extracts possible exam dates from a PDF syllabus and displays them in a review list. Users can select which exams to add, edit the exam title or date before confirming, and send the confirmed exams through the existing event saving system.

Issue: (https://github.com/mverhagen5795-tech/Syllabus-Calender/issues/32)

## 2. My Code

- [Merged PR: Syllabus scanner implementation](https://github.com/mverhagen5795-tech/Syllabus-Calender/pull/31)


## 3. My Tests

### Acceptance Criterion 1

**Criterion:** If a syllabus contains exam dates, the review list should display them.

Before the scanner was enabled, no review list appeared. After the scanner was enabled, the review list displayed the exam dates detected from the syllabus.

![Test 1 before](screenshots/matthew_verhagen_test_1_before.png)

![Test 1 after](screenshots/matthew_verhagen_test_1_after.png)

### Acceptance Criterion 2

**Criterion:** Before confirming an exam, a user can edit the exam date or title.

Before the editing feature was enabled, the detected title and date could not be edited. After the feature was enabled, I edited the exam title and date before adding the exam, and the edited information appeared in the local exams list.

![Test 2 before](screenshots/matthew_verhagen_test_2_before.png)

![Test 2 after](screenshots/matthew_verhagen_test_2_after.png)

## 4. Full Suite

![Full test suite](screenshots/matthew_verhagen_full_suite.png)

Failing tests: None.

## 5. My Risk

**Risk ID:** R-02

**Risk:** The scanner could mistake assignment or project dates for exam dates.

**Did the trigger fire?** No. No assignment or project date appeared incorrectly in the exam review list during testing.

**What I did:** I tested the scanner with a syllabus containing exam dates and other academic dates, reviewed the detected results, and allowed the user to uncheck incorrect matches before adding exams.

**Final status:** Closed