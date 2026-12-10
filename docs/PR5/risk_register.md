# Risk Register (Team 13)

<!-- Sorted by exposure, highest first. Exposure = P x Cost (days).
     Impact: 1 Catastrophic, 2 Critical, 3 Marginal, 4 Negligible.
     Category: Project, Technical, or Business.
     Response: Avoid, Transfer, Mitigate, Accept, or Escalate.
     Status: Open, Watching, Closed, or Became an issue.
     Owner: one person's name-->

| ID | Risk (CTC) | Category | P | Impact | Cost (days) | Exposure | Response | Trigger | Owner | Status |
|----|-----------|----------|---|--------|-------------|----------|----------|---------|-------|--------|
| R-01 |Given that all syllabuses are differently formatted, then there is concern that scanner misses or misreads the exam dates. |Technical|0.5|3| 5 | 2.5 | Mitigate | Test the scanner using ISO, numeric, abbreviated-month, and full-month dates. | Finja | Closed |
| R-02 | Given that a syllabus may contain dates for assignments or projects, then there is concern that the scanner accidentally identifies non exam information as an exam. |Technical | 0.5 | 2 | 4 | 2.0 | Mitigate |Test the scanner using assignment,project, and exam dates  |Matthew  | Closed |
| R-03 | Given that team members are working on different parts of the feature, then there is concern that the parts will not be finished or connected by the deadline. | Project | 0.5 | 2 | 4 | 2.0 |  |  |  |  |
| R-04 | Given that the inherited code has very few automated tests, then there is concern that adding the scanner breaks existing behavior without anyone noticing. | Technical | 0.2 | 2 | 7 | 1.4 | Mitigate | Adding an exam by hand stops creating a Calendar event. | Poulina | Open |
| **CUTOFF** | **-- risks below this line are not actively managed --** |  |  |  |  |  |  |  |  |  |
| R-05 |  |  |  |  |  |  |  |  |  |  |
| R-06 |  |  |  |  |  |  |  |  |  |  |
| R-07 |  |  |  |  |  |  |  |  |  |  |
| R-08 |  |  |  |  |  |  |  |  |  |  |
