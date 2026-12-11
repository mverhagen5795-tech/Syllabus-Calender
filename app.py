import os
import re

from flask import Flask, request, jsonify, redirect, session, url_for
from flask_cors import CORS
from datetime import date as Date,datetime
from pypdf import PdfReader
from werkzeug.middleware.proxy_fix import ProxyFix

from src.exam import Exam
from src.exam_database import ExamDatabase
from src.google_calendar_service import GoogleCalendarService


app = Flask(__name__, static_folder="frontend", static_url_path="")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

app.secret_key = os.getenv(
    "FLASK_SECRET_KEY",
    "local-development-key",
)

CORS(app)

exam_database = ExamDatabase("events.db")
google_calendar_service = GoogleCalendarService()


def normalize_syllabus_date(date_text: str) -> str | None:
    date_text = date_text.strip()

    try:
        return Date.fromisoformat(date_text).isoformat()
    except ValueError:
        pass

    for date_format in (
        "%B %d, %Y",
        "%B %d %Y",
        "%b %d, %Y",
        "%b %d %Y",
        "%m/%d/%Y",
        "%m-%d-%Y",
        "%m.%d.%Y",
        "%m/%d/%y",
        "%m-%d-%y",
        "%m.%d.%y",
    ):
        try:
            return datetime.strptime(date_text, date_format).strftime("%Y-%m-%d")
        except ValueError:
            pass

    return None


@app.route("/")
def home():
    return app.send_static_file("index.html")


@app.route("/authorize")
def authorize_google_calendar():
    redirect_uri = url_for(
        "oauth2callback",
        _external=True,
    )

    try:
        authorization_url, state, code_verifier = (
            google_calendar_service.get_authorization_url(
                redirect_uri
            )
        )
    except FileNotFoundError as error:
        return jsonify({"error": str(error)}), 500

    session["oauth_state"] = state
    session["oauth_code_verifier"] = code_verifier

    return redirect(authorization_url)


@app.route("/oauth2callback")
def oauth2callback():
    state = session.pop("oauth_state", None)
    code_verifier = session.pop(
        "oauth_code_verifier",
        None,
    )

    if not state:
        return jsonify({
            "error": "OAuth state is missing or expired"
        }), 400

    redirect_uri = url_for(
        "oauth2callback",
        _external=True,
    )

    try:
        google_calendar_service.finish_authorization(
            authorization_response=request.url,
            state=state,
            redirect_uri=redirect_uri,
            code_verifier=code_verifier,
        )
    except Exception as error:
        return jsonify({
            "error": f"Google authorization failed: {error}"
        }), 400

    return redirect(url_for("home"))


@app.route("/events", methods=["POST"])
def add_event():
    data = request.get_json() or {}

    required_fields = (
        "course",
        "title",
        "date",
    )

    if any(
        not isinstance(data.get(field), str)
        or not data[field].strip()
        for field in required_fields
    ):
        return jsonify({
            "error": "course, title, and date are required"
        }), 400

    try:
        Date.fromisoformat(data["date"])
    except ValueError:
        return jsonify({
            "error": "date must be in YYYY-MM-DD format"
        }), 400

    exam = Exam(
        exam_id=None,
        course=data["course"],
        title=data["title"],
        date=data["date"],
    )

    if exam_database.exam_exists(exam.course, exam.title, exam.date):
        return jsonify({
            "error": "This exam already exists"
        }), 409

    exam_database.save_exam(exam)

    calendar_added = google_calendar_service.add_exam(exam)

    response = exam.to_dict()
    response["calendar_added"] = calendar_added

    if not calendar_added:
        response["calendar_error"] = (
            getattr(google_calendar_service, "last_error", None)
            or "Unable to add the exam to Google Calendar."
        )

    event_link = getattr(
        google_calendar_service,
        "last_event_link",
        None
    )

    if calendar_added and event_link:
        response["calendar_link"] = event_link

    return jsonify(response), 201


@app.route("/events", methods=["GET"])
def get_events():
    exams = exam_database.get_exams()

    return jsonify([
        exam.to_dict()
        for exam in exams
    ])

@app.route("/scan-syllabus", methods=["POST"])
def scan_syllabus():
    uploaded_file = request.files.get("syllabus")

    if not uploaded_file:
        return jsonify({
            "error": "No syllabus file uploaded"
        }), 400

    if not uploaded_file.filename.lower().endswith(".pdf"):
        return jsonify({
            "error": "Please upload a PDF file"
        }), 400

    reader = PdfReader(uploaded_file)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    date_pattern = (
        r"\b(?:"
        r"\d{4}-\d{1,2}-\d{1,2}"
        r"|"
        r"\d{1,2}[./-]\d{1,2}[./-]\d{2,4}"
        r"|"
        r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|"
        r"May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|"
        r"Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)"
        r"[a-z]*\s+\d{1,2},?\s+\d{4}"
        r")\b"
    )

    possible_exams = []

    for line in text.splitlines():
        if any(
            keyword in line.lower()
            for keyword in ["exam", "midterm", "final", "test"]
        ):
            matching_dates = re.findall(
                date_pattern,
                line,
                re.IGNORECASE,
            )

            for date_text in matching_dates:
                normalized_date = normalize_syllabus_date(date_text)
                if normalized_date is None:
                    continue

                possible_exams.append({
                    "title": line.strip(),
                    "date": normalized_date,
                })

    return jsonify({
        "possible_exams": possible_exams
    }), 200



if __name__ == "__main__":
    app.run(debug=True)
