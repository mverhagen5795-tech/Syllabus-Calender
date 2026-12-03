# Poulina Reipolska

## My Risks

### Risk 1
**CTC:** Given that all syllabuses are differently formatted, then there is concern that scanner misses or misreads the exam dates.
- Category: Technical
- Probability (0 to 1): 0.5
- Impact (1 to 4): 3
- Cost (days): 5
- Exposure (P x Cost): 2.5

### Risk 2
**CTC:** Given that the inherited code has very few automated tests, then there is concern that adding the scanner breaks existing behavior without anyone noticing.
- Category: Technical
- Probability (0 to 1): 0.2
- Impact (1 to 4): 2
- Cost (days): 7
- Exposure (P x Cost): 1.4

---

## RMMM for the Risk I Own

<!-- Only fill this in for a risk above the cutoff that is assigned to you.
     An owner is a person's name, never "the team." -->

**Risk ID: 04**

- **Response:** Mitigate
- **Mitigation (what I do now):** Before the scanner is merged, I write a small set of tests for the existing add-exam flow (adding an exam, saving it, and creating the Google Calendar event), so there is a baseline to check against. I also run these tests on every PR that touches the exam or Calendar code.
- **Monitoring (the trigger I watch):** Any of these tests failing after a PR, or a manual check of adding an exam failing after a merge. I check after every PR to main and once more before Dec 10.
- **Management (contingency if it happens):** Revert the PR that caused the failure, reproduce the problem on a separate branch, fix it there, and re-merge only after the tests pass. If the fix takes more than a day, I raise it with the team and cut the least important scanner feature (such as editing titles in the review list) rather than ship a broken add-exam flow.
- **Status:** Open

---

## AI Disclosure

<!-- If a tool helped you, say which tool and what it helped with. -->
