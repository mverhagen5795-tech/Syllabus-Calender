# Poulina Reipolska - Team 13
 
## 1. My Part
I built the styling (CSS) for the syllabus scanner page: made the layout a little more lively and easy on the eyes. Issue: [Link]
## 2. My Code
- [[PR link, "Closes #30"]](https://github.com/mverhagen5795-tech/Syllabus-Calender/pull/30) (approved by: [teammate])
 
## 3. My Tests
 
| Test | Acceptance criterion |
|---|---|
| `AC1: review list shows exactly the midterm and the final with correct titles and dates` | AC1: a syllabus with a midterm and a final shows exactly those two in the review list with the right titles and dates |
| `AC2: only the checked, edited exam is sent to /events` | AC2: after editing a title and date and unchecking one exam, only the checked, edited exam is sent to the backend |
 
Before (fails, scanner UI not in yet):
 
![before](screenshots/poulina_reipolska_test_before.png)
 
After (passes):
 
![after](screenshots/poulina_reipolska_test_after.png)
 
## 4. Full Suite
![full suite](screenshots/poulina_reipolska_full_suite.png)
 
Still failing: [none / test name, one-line reason]
 
## 5. My Risk
- Risk ID: 04 (adding the scanner breaks the existing add-exam flow)
- Did the trigger fire? No
- What I did: [e.g. wrote baseline tests for add-exam, ran them on each PR, checked once more before Dec 10]
- Final status: Closed
