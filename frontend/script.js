console.log("script loaded");

const form = document.querySelector("form");

form.addEventListener("submit", (e) => {
  e.preventDefault();

  const newExam = {
    course: document.getElementById("course").value,
    title: document.getElementById("title").value,
    date: document.getElementById("date").value,
  };

  fetch("http://127.0.0.1:5000/events", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(newExam),
  })
    .then((response) => response.json())
    .then((savedExam) => {
      const item = document.createElement("li");

      item.textContent =
        savedExam.course +
        " - " +
        savedExam.title +
        " - " +
        savedExam.date;

      document.getElementById("event-list").appendChild(item);

      const status = document.getElementById("status");

      if (savedExam.calendar_added) {
        status.textContent = "Saved and added to Google Calendar.";

        if (savedExam.calendar_link) {
          status.innerHTML += ` <a href="${savedExam.calendar_link}" target="_blank">Open event</a>`;
        }
      } else {
        status.textContent =
          "Saved locally, but Google Calendar is not connected. Click Connect Google Calendar first.";
      }
    })
    .catch(() => {
      document.getElementById("status").textContent =
        "Could not reach the Flask backend.";
    });
});

fetch("http://127.0.0.1:5000/events")
  .then((response) => response.json())
  .then((exams) => {
    exams.forEach((exam) => {
      const item = document.createElement("li");

      item.textContent =
        exam.course + " - " + exam.title + " - " + exam.date;

      document.getElementById("event-list").appendChild(item);
    });
  })
  .catch(() => {
    document.getElementById("status").textContent =
      "Could not load saved exams from the Flask backend.";
  });

  const scanForm = document.getElementById("scan-form");
const scanResults = document.getElementById("scan-results");

scanForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    const fileInput = document.getElementById("syllabus-file");
    const formData = new FormData();

    formData.append("syllabus", fileInput.files[0]);

    scanResults.textContent = "Scanning syllabus...";

    try {
        const response = await fetch(
            "http://127.0.0.1:5000/scan-syllabus",
            {
                method: "POST",
                body: formData
            }
        );

        const results = await response.json();

        if (!response.ok) {
            scanResults.textContent = results.error;
            return;
        }

        if (results.possible_exams.length === 0) {
            scanResults.textContent =
                "No possible exams were found.";
            return;
        }

        scanResults.innerHTML = `
            <h3>Select Exams to Add</h3>
            <div id="exam-options"></div>
            <button id="add-selected-exams">
                Add Selected Exams to Calendar
            </button>
            <p id="add-status"></p>
        `;

        const examOptions =
            document.getElementById("exam-options");

        results.possible_exams.forEach(function(exam, index) {
            const examRow = document.createElement("div");

            examRow.innerHTML = `
                <label>
                    <input
                        type="checkbox"
                        class="exam-checkbox"
                        data-index="${index}"
                        checked
                    >

                    <input
                        type="text"
                        class="exam-title"
                        data-index="${index}"
                        value="${exam.title}"
                    >

                    <input
                        type="date"
                        class="exam-date"
                        data-index="${index}"
                        value="${exam.date}"
                    >
                </label>
            `;

            examOptions.appendChild(examRow);
        });

        document
            .getElementById("add-selected-exams")
            .addEventListener("click", async function() {
                const courseInput =
                    document.getElementById("scan-course");

                const course = courseInput.value.trim();

                if (!course) {
                    document.getElementById("add-status")
                        .textContent =
                        "Please enter a course name.";
                    return;
                }

                const selectedCheckboxes =
                    document.querySelectorAll(
                        ".exam-checkbox:checked"
                    );

                const status =
                    document.getElementById("add-status");

                let addedCount = 0;

                for (const checkbox of selectedCheckboxes) {
                    const index = checkbox.dataset.index;

                    const titleInput =
                        document.querySelector(
                            `.exam-title[data-index="${index}"]`
                        );

                    const dateInput =
                        document.querySelector(
                            `.exam-date[data-index="${index}"]`
                        );

                    const examData = {
                        course: course,
                        title: titleInput.value,
                        date: dateInput.value
                    };

                    const addResponse = await fetch(
                        "http://127.0.0.1:5000/events",
                        {
                            method: "POST",
                            headers: {
                                "Content-Type":
                                    "application/json"
                            },
                            body: JSON.stringify(examData)
                        }
                    );

                    if (addResponse.ok) {
                        addedCount++;
                    }
                }

                status.textContent =
                    `${addedCount} exam(s) added successfully.`;

                if(addedCount > 0) {
                  setTimeout(function() {
                    window.location.reload();
                },1000);
              }
            });
    } catch (error) {
        scanResults.textContent =
            "Could not connect to the Flask backend.";
    }
});