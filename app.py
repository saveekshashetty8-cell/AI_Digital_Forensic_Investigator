import os
import io
import json
import random
import secrets
import sqlite3
import smtplib
from email.message import EmailMessage
from datetime import datetime, timedelta
from functools import wraps

from flask import (
    Flask, render_template, request, redirect, url_for,
    session, flash, send_file, jsonify
)
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from dotenv import load_dotenv
from gtts import gTTS
from PIL import Image

from analyzer import analyze_content
from translator import build_explanations
from report_generator import generate_pdf_report

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dfi-dev-secret-key-2026")
DB_PATH = os.path.join(BASE_DIR, "forensic.db")
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
REPORT_DIR = os.path.join(BASE_DIR, "reports")
ALLOWED_EXT = {"png", "jpg", "jpeg", "webp", "bmp"}

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'user',
            linked_guardian_email TEXT,
            created_at TEXT NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS otp_codes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL,
            code TEXT NOT NULL,
            purpose TEXT NOT NULL DEFAULT 'reset',
            expires_at TEXT NOT NULL,
            used INTEGER NOT NULL DEFAULT 0
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            input_type TEXT NOT NULL,
            original_content TEXT NOT NULL,
            risk_score INTEGER NOT NULL,
            risk_level TEXT NOT NULL,
            signal_keys TEXT NOT NULL,
            signal_details TEXT NOT NULL,
            explanation_en TEXT NOT NULL,
            explanation_kn TEXT NOT NULL,
            explanation_ta TEXT NOT NULL,
            explanation_te TEXT NOT NULL,
            explanation_hi TEXT NOT NULL DEFAULT '',
            explanation_tcy TEXT NOT NULL DEFAULT '',
            shared_with_guardian INTEGER NOT NULL DEFAULT 0,
            guardian_email TEXT,
            share_token TEXT UNIQUE NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)
    # Migrate older DBs smoothly by adding missing columns if needed
    existing_cols = {row["name"] for row in cur.execute("PRAGMA table_info(scans)").fetchall()}
    if "explanation_hi" not in existing_cols:
        cur.execute("ALTER TABLE scans ADD COLUMN explanation_hi TEXT NOT NULL DEFAULT ''")
    if "explanation_tcy" not in existing_cols:
        cur.execute("ALTER TABLE scans ADD COLUMN explanation_tcy TEXT NOT NULL DEFAULT ''")
    conn.commit()
    conn.close()


init_db()


def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in to continue.", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return wrapper


def send_guardian_alert_email(
    to_email: str,
    owner_name: str,
    risk_level: str,
    risk_score: int,
    message_text: str,
    share_url: str,
) -> tuple[bool, str]:
    host = os.getenv("SMTP_HOST", "smtp.gmail.com").strip()
    user = os.getenv("SMTP_USER", "").strip()
    password = os.getenv("SMTP_PASS", "").replace(" ", "").strip()
    port = int(os.getenv("SMTP_PORT", "587"))

    if not user or not password or user == "your-email@gmail.com":
        return False, "SMTP_USER or SMTP_PASS is missing in .env"

    try:
        msg = EmailMessage()
        msg["Subject"] = f"Guardian Alert: {risk_level} Message Shared by {owner_name}"
        msg["From"] = user
        msg["To"] = to_email
        msg.set_content(
            f"Hello,\n\n"
            f"{owner_name} has explicitly granted you permission to view a suspicious message "
            f"analyzed by AI Digital Forensic Investigator.\n\n"
            f"Risk Level: {risk_level} ({risk_score}/100)\n"
            f"Message Content:\n{message_text}\n\n"
            f"Full Report & Audio Explanation: {share_url}\n\n"
            f"You can also log in to the Guardian Portal using {to_email}."
        )
        with smtplib.SMTP(host, port, timeout=15) as server:
            server.ehlo()
            server.starttls()
            server.ehlo()
            server.login(user, password)
            server.send_message(msg)
        return True, "Email sent"
    except Exception as e:
        print("Guardian Email Error:", e)
        return False, str(e)


def send_otp_email(to_email: str, code: str) -> bool:
    host = os.getenv("SMTP_HOST", "smtp.gmail.com").strip()
    user = os.getenv("SMTP_USER", "").strip()
    password = os.getenv("SMTP_PASS", "").replace(" ", "").strip()
    port = int(os.getenv("SMTP_PORT", "587"))
    if not (host and user and password and user != "your-email@gmail.com"):
        return False
    try:
        msg = EmailMessage()
        msg["Subject"] = "Your AI Digital Forensic Investigator Verification Code"
        msg["From"] = user
        msg["To"] = to_email
        msg.set_content(f"Your 6-digit verification code is: {code}\nThis code expires in 10 minutes.")
        with smtplib.SMTP(host, port, timeout=15) as server:
            server.ehlo()
            server.starttls()
            server.ehlo()
            server.login(user, password)
            server.send_message(msg)
        return True
    except Exception as e:
        print("OTP Email Error:", e)
        return False


def extract_text_from_image(image_path: str) -> tuple[str, str | None]:
    try:
        import pytesseract
        default_win_tesseract = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
        if os.path.exists(default_win_tesseract):
            pytesseract.pytesseract.tesseract_cmd = default_win_tesseract
        img = Image.open(image_path)
        text = pytesseract.image_to_string(img).strip()
        if not text:
            return "", "Image uploaded, but no readable text was detected. Try a clearer screenshot."
        return text, None
    except Exception as e:
        return "", f"OCR requires Tesseract installed on the system ({str(e)[:80]}). You can also paste the text manually."


@app.route("/")
def index():
    if "user_id" in session:
        if session.get("role") == "guardian":
            return redirect(url_for("guardian_dashboard"))
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        phone = request.form.get("phone", "").strip()
        password = request.form.get("password", "")
        role = request.form.get("role", "user")
        guardian_email = request.form.get("guardian_email", "").strip().lower()

        if not name or not email or not password:
            flash("Name, email, and password are required.", "danger")
            return render_template("register.html")

        conn = get_db()
        try:
            conn.execute(
                """INSERT INTO users (name, email, phone, password_hash, role, linked_guardian_email, created_at)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (name, email, phone, generate_password_hash(password), role, guardian_email, datetime.now().isoformat())
            )
            conn.commit()
            flash("Registration successful! Please log in.", "success")
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            flash("An account with this email already exists.", "danger")
        finally:
            conn.close()
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        conn = get_db()
        user = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        conn.close()
        if user and check_password_hash(user["password_hash"], password):
            session["user_id"] = user["id"]
            session["name"] = user["name"]
            session["email"] = user["email"]
            session["role"] = user["role"]
            flash(f"Welcome back, {user['name']}!", "success")
            if user["role"] == "guardian":
                return redirect(url_for("guardian_dashboard"))
            return redirect(url_for("dashboard"))
        flash("Invalid email or password.", "danger")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("login"))


@app.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        conn = get_db()
        user = conn.execute("SELECT id FROM users WHERE email = ?", (email,)).fetchone()
        if not user:
            conn.close()
            flash("No account found with that email address.", "danger")
            return render_template("forgot_password.html")

        code = f"{random.randint(100000, 999999)}"
        expires_at = (datetime.now() + timedelta(minutes=10)).isoformat()
        conn.execute(
            "INSERT INTO otp_codes (email, code, purpose, expires_at, used) VALUES (?, ?, 'reset', ?, 0)",
            (email, code, expires_at)
        )
        conn.commit()
        conn.close()

        sent = send_otp_email(email, code)
        session["reset_email"] = email
        if sent:
            flash("A 6-digit verification code has been sent to your email.", "success")
        else:
            session["demo_otp"] = code
            flash(f"Demo Mode (SMTP not configured): Your verification code is {code}", "info")
        return redirect(url_for("verify_otp"))
    return render_template("forgot_password.html")


@app.route("/verify-otp", methods=["GET", "POST"])
def verify_otp():
    email = session.get("reset_email")
    if not email:
        flash("Please request a verification code first.", "warning")
        return redirect(url_for("forgot_password"))

    if request.method == "POST":
        code = request.form.get("code", "").strip()
        new_password = request.form.get("new_password", "")
        if len(new_password) < 6:
            flash("New password must be at least 6 characters.", "danger")
            return render_template("verify_otp.html", email=email, demo_otp=session.get("demo_otp"))

        conn = get_db()
        record = conn.execute(
            """SELECT * FROM otp_codes
               WHERE email = ? AND code = ? AND used = 0
               ORDER BY id DESC LIMIT 1""",
            (email, code)
        ).fetchone()
        if not record:
            conn.close()
            flash("Invalid verification code.", "danger")
            return render_template("verify_otp.html", email=email, demo_otp=session.get("demo_otp"))

        if datetime.fromisoformat(record["expires_at"]) < datetime.now():
            conn.close()
            flash("Verification code has expired. Please request a new one.", "danger")
            return redirect(url_for("forgot_password"))

        conn.execute("UPDATE otp_codes SET used = 1 WHERE id = ?", (record["id"],))
        conn.execute(
            "UPDATE users SET password_hash = ? WHERE email = ?",
            (generate_password_hash(new_password), email)
        )
        conn.commit()
        conn.close()

        session.pop("reset_email", None)
        session.pop("demo_otp", None)
        flash("Password updated successfully! Please log in with your new password.", "success")
        return redirect(url_for("login"))

    return render_template("verify_otp.html", email=email, demo_otp=session.get("demo_otp"))


@app.route("/dashboard")
@login_required
def dashboard():
    conn = get_db()
    user = conn.execute("SELECT * FROM users WHERE id = ?", (session["user_id"],)).fetchone()
    scans = conn.execute(
        "SELECT * FROM scans WHERE user_id = ? ORDER BY id DESC LIMIT 15",
        (session["user_id"],)
    ).fetchall()
    conn.close()
    return render_template("dashboard.html", user=user, scans=scans)


@app.route("/update-guardian", methods=["POST"])
@login_required
def update_guardian():
    guardian_email = request.form.get("guardian_email", "").strip().lower()
    conn = get_db()
    conn.execute("UPDATE users SET linked_guardian_email = ? WHERE id = ?", (guardian_email, session["user_id"]))
    conn.commit()
    conn.close()
    flash("Trusted guardian email updated.", "success")
    return redirect(url_for("dashboard"))


@app.route("/analyze", methods=["POST"])
@login_required
def analyze():
    input_type = request.form.get("input_type", "text")
    content = ""

    if input_type == "image":
        file = request.files.get("image_file")
        if not file or not file.filename:
            flash("Please choose a screenshot or image file.", "danger")
            return redirect(url_for("dashboard"))
        ext = file.filename.rsplit(".", 1)[-1].lower() if "." in file.filename else ""
        if ext not in ALLOWED_EXT:
            flash("Unsupported image format. Use PNG, JPG, JPEG, WEBP, or BMP.", "danger")
            return redirect(url_for("dashboard"))
        filename = f"{secrets.token_hex(6)}_{secure_filename(file.filename)}"
        save_path = os.path.join(UPLOAD_DIR, filename)
        file.save(save_path)
        extracted, err = extract_text_from_image(save_path)
        if err and not extracted:
            flash(err, "warning")
            return redirect(url_for("dashboard"))
        content = extracted
    else:
        content = request.form.get("content", "").strip()
        if not content:
            flash("Please paste a message or URL to analyze.", "danger")
            return redirect(url_for("dashboard"))

    result = analyze_content(content, input_type=input_type)
    explanations = build_explanations(result["risk_level"], result["risk_score"], result["signal_keys"])
    share_token = secrets.token_urlsafe(12)

    conn = get_db()
    user = conn.execute("SELECT linked_guardian_email FROM users WHERE id = ?", (session["user_id"],)).fetchone()
    guardian_email = user["linked_guardian_email"] if user else ""

    cur = conn.execute(
        """INSERT INTO scans (
            user_id, input_type, original_content, risk_score, risk_level,
            signal_keys, signal_details, explanation_en, explanation_kn,
            explanation_ta, explanation_te, explanation_hi, explanation_tcy,
            shared_with_guardian, guardian_email, share_token, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 0, ?, ?, ?)""",
        (
            session["user_id"], input_type, content, result["risk_score"], result["risk_level"],
            json.dumps(result["signal_keys"]), json.dumps(result["signal_details"]),
            explanations["en"], explanations["kn"], explanations["ta"],
            explanations["te"], explanations["hi"], explanations["tcy"],
            guardian_email, share_token, datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )
    )
    scan_id = cur.lastrowid
    conn.commit()
    conn.close()
    return redirect(url_for("view_result", scan_id=scan_id))


@app.route("/result/<int:scan_id>")
@login_required
def view_result(scan_id):
    conn = get_db()
    scan = conn.execute("SELECT * FROM scans WHERE id = ?", (scan_id,)).fetchone()
    user = conn.execute("SELECT * FROM users WHERE id = ?", (session["user_id"],)).fetchone()
    conn.close()

    if not scan:
        flash("Scan record not found.", "danger")
        return redirect(url_for("dashboard"))

    is_owner = scan["user_id"] == session["user_id"]
    is_allowed_guardian = (
        session.get("role") == "guardian"
        and scan["shared_with_guardian"] == 1
        and (scan["guardian_email"] or "").lower() == session.get("email", "").lower()
    )
    if not (is_owner or is_allowed_guardian):
        flash("You do not have permission to view this message.", "danger")
        return redirect(url_for("dashboard"))

    scan_dict = dict(scan)
    scan_dict["signal_details_list"] = json.loads(scan["signal_details"])
    if not scan_dict.get("explanation_hi") or not scan_dict.get("explanation_tcy"):
        rebuilt = build_explanations(
            scan_dict["risk_level"], scan_dict["risk_score"], json.loads(scan_dict["signal_keys"])
        )
        scan_dict["explanation_hi"] = rebuilt["hi"]
        scan_dict["explanation_tcy"] = rebuilt["tcy"]

    return render_template("result.html", scan=scan_dict, user=user, is_owner=is_owner)


@app.route("/toggle-guardian-share/<int:scan_id>", methods=["POST"])
@login_required
def toggle_guardian_share(scan_id):
    conn = get_db()
    scan = conn.execute(
        "SELECT * FROM scans WHERE id = ? AND user_id = ?",
        (scan_id, session["user_id"]),
    ).fetchone()
    user = conn.execute(
        "SELECT linked_guardian_email FROM users WHERE id = ?",
        (session["user_id"],),
    ).fetchone()

    if not scan:
        conn.close()
        flash("Scan not found.", "danger")
        return redirect(url_for("dashboard"))

    guardian_email = (user["linked_guardian_email"] or "").strip().lower()
    if not guardian_email and scan["shared_with_guardian"] == 0:
        conn.close()
        flash("Please add a Trusted Guardian email on your Dashboard first.", "warning")
        return redirect(url_for("view_result", scan_id=scan_id))

    new_status = 0 if scan["shared_with_guardian"] == 1 else 1
    conn.execute(
        "UPDATE scans SET shared_with_guardian = ?, guardian_email = ? WHERE id = ?",
        (new_status, guardian_email, scan_id),
    )
    conn.commit()
    conn.close()

    if new_status == 1:
        share_url = url_for("shared_report", token=scan["share_token"], _external=True)
        emailed, reason = send_guardian_alert_email(
            guardian_email,
            session.get("name", "User"),
            scan["risk_level"],
            scan["risk_score"],
            scan["original_content"],
            share_url,
        )
        if emailed:
            flash(
                f"Permission granted! Email with the message sent to guardian ({guardian_email}).",
                "success",
            )
        else:
            flash(
                f"Permission granted in Guardian Portal, but email failed: {reason}",
                "warning",
            )
    else:
        flash("Permission revoked. Your guardian can no longer view this message.", "info")

    return redirect(url_for("view_result", scan_id=scan_id))


@app.route("/guardian")
@login_required
def guardian_dashboard():
    conn = get_db()
    shared_scans = conn.execute(
        """SELECT s.*, u.name AS owner_name, u.email AS owner_email
           FROM scans s
           JOIN users u ON s.user_id = u.id
           WHERE s.shared_with_guardian = 1 AND LOWER(s.guardian_email) = LOWER(?)
           ORDER BY s.id DESC""",
        (session.get("email", ""),)
    ).fetchall()
    conn.close()
    return render_template("guardian.html", scans=shared_scans)


@app.route("/report/<int:scan_id>")
def download_report(scan_id):
    token = request.args.get("token")
    conn = get_db()
    scan = conn.execute("SELECT * FROM scans WHERE id = ?", (scan_id,)).fetchone()
    if not scan:
        conn.close()
        flash("Report not found.", "danger")
        return redirect(url_for("dashboard"))

    owner = conn.execute("SELECT name FROM users WHERE id = ?", (scan["user_id"],)).fetchone()
    conn.close()

    allowed = (token and token == scan["share_token"]) or (
        "user_id" in session and (
            session["user_id"] == scan["user_id"]
            or (scan["shared_with_guardian"] == 1 and (scan["guardian_email"] or "").lower() == session.get("email", "").lower())
        )
    )
    if not allowed:
        flash("Permission denied for this report.", "danger")
        return redirect(url_for("login"))

    scan_dict = dict(scan)
    scan_dict["signal_details_list"] = json.loads(scan["signal_details"])
    pdf_path = os.path.join(REPORT_DIR, f"DFI_Report_{scan_id}.pdf")
    generate_pdf_report(scan_dict, owner["name"] if owner else "User", pdf_path)
    return send_file(pdf_path, as_attachment=True, download_name=f"AI_Forensic_Report_{scan_id}.pdf")


@app.route("/shared/<token>")
def shared_report(token):
    conn = get_db()
    scan = conn.execute("SELECT * FROM scans WHERE share_token = ?", (token,)).fetchone()
    if not scan:
        conn.close()
        flash("Invalid or expired share link.", "danger")
        return redirect(url_for("login"))
    owner = conn.execute("SELECT name FROM users WHERE id = ?", (scan["user_id"],)).fetchone()
    conn.close()
    scan_dict = dict(scan)
    scan_dict["signal_details_list"] = json.loads(scan["signal_details"])
    return render_template("shared_report.html", scan=scan_dict, owner_name=owner["name"] if owner else "User")


@app.route("/api/tts", methods=["POST"])
def text_to_speech():
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    lang = data.get("lang", "en")
    if lang not in {"en", "kn", "ta", "te", "hi", "tcy"}:
        lang = "en"
    # gTTS does not yet have a native Tulu voice; fall back to Kannada voice
    tts_lang = "kn" if lang == "tcy" else lang
    if not text:
        return jsonify({"error": "No text provided"}), 400
    try:
        buf = io.BytesIO()
        tts = gTTS(text=text, lang=tts_lang)
        tts.write_to_fp(buf)
        buf.seek(0)
        return send_file(buf, mimetype="audio/mpeg")
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG", "true").lower() == "true", host="127.0.0.1", port=5000)
