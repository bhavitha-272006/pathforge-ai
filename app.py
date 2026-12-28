# app.py
import json
import os
import re
import logging
from datetime import datetime, timedelta

from flask import (Flask, render_template, request, redirect,
                   url_for, session, flash, jsonify)
from flask_login import (LoginManager, login_user, logout_user,
                         login_required, current_user)
from flask_wtf.csrf import CSRFProtect
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv

from models import (
    db, User, Progress, RoadmapHistory, NodeProgress, VALID_NODE_STATUSES,
    ProjectSuggestion, UserProject, VALID_PROJECT_STATUSES, StudySchedule,
    SkillQuizAttempt
)
from planner import get_roadmap
from converters import skills_to_nodes, old_progress_to_node_statuses
from roadmap_schedule import (
    apply_schedule_estimate,
    hours_for_pace,
)

load_dotenv()

# ── Logging ──────────────────────────────────────────────────────────────────
logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

# ── App ───────────────────────────────────────────────────────────────────────
app = Flask(__name__)

_SECRET = os.environ.get("SECRET_KEY", "").strip()
if not _SECRET or _SECRET == "change-me-to-a-long-random-string":
    log.warning(
        "⚠️  SECRET_KEY is missing or uses the default placeholder. "
        "Sessions are insecure. Set a strong SECRET_KEY in your .env file."
    )
    _SECRET = "dev-secret-key-change-in-production"
app.secret_key = _SECRET
csrf = CSRFProtect(app)

# ── Database ──────────────────────────────────────────────────────────────────
def _database_url_from_env():
    return os.environ.get("DATABASE_URL", "sqlite:///database.db").strip()


DATABASE_URL = _database_url_from_env()
# Render gives postgres:// but SQLAlchemy needs postgresql://
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)
app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_URL
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SESSION_PERMANENT"] = False

db.init_app(app)

login_manager = LoginManager(app)
login_manager.login_view = "login"
login_manager.login_message = "Please log in to access this page."


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


def _roadmap_progress_map(roadmap_id, user_id, roadmap_data):
    rows = NodeProgress.query.filter_by(
        user_id=user_id, roadmap_id=roadmap_id
    ).all()
    if rows:
        return {row.node_id: row.status for row in rows}

    legacy_rows = Progress.query.filter_by(
        user_id=user_id, roadmap_id=roadmap_id
    ).all()
    old_map = {row.skill_name: row.completed for row in legacy_rows}
    return old_progress_to_node_statuses(old_map, roadmap_data)


def _roadmap_json_for_storage(roadmap_data):
    stored_data = dict(roadmap_data)
    stored_data.pop("pace", None)
    stored_data.pop("schedule_estimate", None)
    return json.dumps(stored_data)


def _save_entry_schedule(entry, roadmap_data, progress_map, hours_per_day=None):
    hours = entry.hours_per_day if hours_per_day is None else hours_per_day
    roadmap_data = apply_schedule_estimate(roadmap_data, progress_map, hours)
    entry.duration = roadmap_data["duration"]
    entry.hours_per_day = roadmap_data["hours_per_day"]
    entry.roadmap_json = _roadmap_json_for_storage(roadmap_data)
    return roadmap_data


def _prepare_entry_roadmap(entry, progress_map=None):
    roadmap_data = json.loads(entry.roadmap_json)
    if "nodes" not in roadmap_data:
        roadmap_data = skills_to_nodes(roadmap_data)
    if progress_map is None:
        progress_map = _roadmap_progress_map(
            entry.id, entry.user_id, roadmap_data
        )

    roadmap_data = _save_entry_schedule(entry, roadmap_data, progress_map)
    return roadmap_data, progress_map


# ── DB init (additive — never drops tables) ───────────────────────────────────
with app.app_context():
    db.create_all()


# ── HOME ──────────────────────────────────────────────────────────────────────
@app.route("/")
def index():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))
    return render_template("index.html")


# ── SIGNUP ────────────────────────────────────────────────────────────────────
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email    = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm  = request.form.get("confirm_password", "")

        if not username or not email or not password:
            flash("All fields are required.", "error")
            return render_template("signup.html")
        if len(username) < 2 or len(username) > 80:
            flash("Username must be 2–80 characters.", "error")
            return render_template("signup.html")
        if len(password) < 8:
            flash("Password must be at least 8 characters.", "error")
            return render_template("signup.html")
        if password != confirm:
            flash("Passwords do not match.", "error")
            return render_template("signup.html")
        if "@" not in email or "." not in email.split("@")[-1]:
            flash("Please enter a valid email address.", "error")
            return render_template("signup.html")
        if User.query.filter_by(email=email).first():
            flash("Email already registered.", "error")
            return render_template("signup.html")
        if User.query.filter_by(username=username).first():
            flash("Username already taken.", "error")
            return render_template("signup.html")

        user = User(
            username=username,
            email=email,
            password=generate_password_hash(password)   # werkzeug pbkdf2:sha256
        )
        db.session.add(user)
        db.session.commit()
        login_user(user)
        flash("Account created! Welcome to PathForge.", "success")
        return redirect(url_for("dashboard"))

    return render_template("signup.html")


# ── LOGIN ─────────────────────────────────────────────────────────────────────
@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))
    if request.method == "POST":
        email    = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not email or not password:
            flash("Email and password are required.", "error")
            return render_template("login.html")
        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            flash(f"Welcome back, {user.username}!", "success")
            # Safe redirect: only allow relative paths
            next_page = request.args.get("next", "")
            if next_page and next_page.startswith("/") and not next_page.startswith("//"):
                return redirect(next_page)
            return redirect(url_for("dashboard"))
        flash("Invalid email or password.", "error")
    return render_template("login.html")


# ── LOGOUT ────────────────────────────────────────────────────────────────────
@app.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("index"))


# ── DASHBOARD ─────────────────────────────────────────────────────────────────
@app.route("/dashboard")
@login_required
def dashboard():
    history = RoadmapHistory.query.filter_by(user_id=current_user.id)\
                .order_by(RoadmapHistory.created_at.desc()).all()
    for entry in history:
        _prepare_entry_roadmap(entry)
    db.session.commit()

    total_roadmaps = len(history)
    active_roadmap = next((h for h in history if h.status == "active"), None)

    # Overall skill stats across all roadmaps (legacy Progress table)
    all_progress     = Progress.query.filter_by(user_id=current_user.id).all()
    total_skills     = len(all_progress)
    completed_skills = sum(1 for p in all_progress if p.completed)
    overall_pct      = round((completed_skills / total_skills * 100) if total_skills else 0)

    # Active roadmap progress (from NodeProgress for new roadmaps)
    active_done  = 0
    active_total = 0
    active_pct   = 0
    if active_roadmap:
        np_rows = NodeProgress.query.filter_by(
            user_id=current_user.id,
            roadmap_id=active_roadmap.id
        ).all()
        if np_rows:
            active_total = len([r for r in np_rows if r.status != "skipped"])
            active_done  = len([r for r in np_rows if r.status == "done"])
            active_pct   = round((active_done / active_total * 100) if active_total else 0)
        else:
            # Fallback to legacy Progress
            prog = Progress.query.filter_by(
                user_id=current_user.id, roadmap_id=active_roadmap.id
            ).all()
            active_total = len(prog)
            active_done  = sum(1 for p in prog if p.completed)
            active_pct   = round((active_done / active_total * 100) if active_total else 0)

    return render_template(
        "dashboard.html",
        history=history,
        active_roadmap=active_roadmap,
        total_roadmaps=total_roadmaps,
        total_skills=total_skills,
        completed_skills=completed_skills,
        overall_pct=overall_pct,
        active_done=active_done,
        active_total=active_total,
        active_pct=active_pct,
    )


# ── GENERATE FORM ─────────────────────────────────────────────────────────────
@app.route("/generate", methods=["GET"])
@login_required
def generate():
    # Restore form values saved when AI generation failed (B13 fix)
    prefill = session.pop("generate_prefill", {})
    return render_template("generate.html", prefill=prefill)


@app.route("/api/skill-quiz", methods=["POST"])
@login_required
def api_create_skill_quiz():
    data = request.get_json(silent=True) or {}
    goal = data.get("goal")
    if not isinstance(goal, str) or not goal.strip():
        return jsonify({"success": False, "error": "Career goal is required."}), 400
    goal = goal.strip()
    if len(goal) > 200:
        return jsonify({"success": False, "error": "Career goal is too long (max 200 characters)."}), 400

    from skill_quiz import generate_quiz, public_questions

    try:
        questions = generate_quiz(goal)
    except Exception as error:
        log.warning("[skill_quiz_generation]: %s", error)
        return jsonify({
            "success": False,
            "manual_fallback": True,
            "error": "Skill quiz is unavailable. Choose your level manually.",
        }), 503

    now = datetime.utcnow()
    SkillQuizAttempt.query.filter(
        SkillQuizAttempt.user_id == current_user.id,
        SkillQuizAttempt.expires_at <= now,
    ).delete(synchronize_session=False)
    attempt = SkillQuizAttempt(
        user_id=current_user.id,
        goal=goal,
        questions_json=json.dumps(questions),
        expires_at=now + timedelta(minutes=30),
    )
    db.session.add(attempt)
    db.session.commit()
    return jsonify({
        "success": True,
        "attempt_id": attempt.id,
        "goal": goal,
        "questions": public_questions(questions),
    }), 201


@app.route("/api/skill-quiz/<string:attempt_id>/submit", methods=["POST"])
@login_required
def api_submit_skill_quiz(attempt_id):
    attempt = SkillQuizAttempt.query.filter_by(
        id=attempt_id, user_id=current_user.id
    ).first()
    if not attempt:
        return jsonify({"success": False, "error": "Quiz attempt not found."}), 404
    if attempt.expires_at <= datetime.utcnow():
        return jsonify({"success": False, "error": "Quiz attempt has expired."}), 410
    if attempt.completed_at:
        return jsonify({"success": False, "error": "Quiz attempt was already submitted."}), 409

    data = request.get_json(silent=True) or {}
    answers = data.get("answers")
    questions = json.loads(attempt.questions_json)
    expected_ids = {question["id"] for question in questions}
    if not isinstance(answers, dict) or set(answers) != expected_ids:
        return jsonify({"success": False, "error": "Answer all six quiz questions."}), 400
    if any(
        isinstance(answer, bool) or not isinstance(answer, int) or not 0 <= answer < 4
        for answer in answers.values()
    ):
        return jsonify({"success": False, "error": "Each answer must select one of the four choices."}), 400

    from skill_quiz import score_quiz

    scores, suggested_level = score_quiz(questions, answers)
    attempt.completed_at = datetime.utcnow()
    db.session.commit()
    return jsonify({
        "success": True,
        "scores": scores,
        "suggested_level": suggested_level,
    })


# ── GENERATE POST ─────────────────────────────────────────────────────────────
@app.route("/generate", methods=["POST"])
@login_required
def generate_post():
    goal  = request.form.get("goal", "").strip()
    level = request.form.get("level", "beginner")
    pace = request.form.get("pace", "regular").strip().lower()
    try:
        hours_per_day = hours_for_pace(pace)
    except ValueError:
        flash("Please choose Light, Regular, or Intensive study pace.", "error")
        return redirect(url_for("generate"))

    if not goal:
        flash("Please enter a career goal.", "error")
        return redirect(url_for("generate"))

    if len(goal) > 200:
        flash("Career goal is too long (max 200 characters).", "error")
        return redirect(url_for("generate"))

    roadmap = get_roadmap(goal, level)

    if roadmap.get("source") == "ai_error":
        error_msg = roadmap.get("error", "Unknown error")
        # Save form values so user doesn't have to retype (B13)
        session["generate_prefill"] = {
            "goal": goal, "level": level,
            "pace": pace,
        }
        if "GROQ_API_KEY" in error_msg:
            flash("Groq API key missing. Add GROQ_API_KEY=gsk_xxx to your .env and restart.", "error")
        elif "invalid JSON" in error_msg.lower() or "Invalid JSON" in error_msg:
            flash("AI returned an invalid response. Please try again — it usually works on retry.", "error")
        elif "timeout" in error_msg.lower():
            flash("AI generation timed out. Please try again in a moment.", "error")
        else:
            flash(f"AI generation failed: {error_msg}", "error")
        return redirect(url_for("generate"))

    roadmap = apply_schedule_estimate(roadmap, {}, hours_per_day)

    # Save roadmap to history
    career_name = roadmap.get("career", roadmap.get("goal", goal))
    history_entry = RoadmapHistory(
        user_id       = current_user.id,
        goal          = career_name,
        level         = roadmap.get("level", level),
        duration      = roadmap["duration"],
        hours_per_day = roadmap["hours_per_day"],
        source        = roadmap.get("source", "curated"),
        roadmap_json  = _roadmap_json_for_storage(roadmap),
        status        = "active",
    )

    # Set any previous active roadmaps to paused (explicit loop — B9 fix)
    prev_active = RoadmapHistory.query.filter_by(
        user_id=current_user.id, status="active"
    ).all()
    for prev in prev_active:
        prev.status = "paused"

    db.session.add(history_entry)
    db.session.commit()

    # Pre-populate NodeProgress rows as not_started
    for node in roadmap.get("nodes", []):
        for n in [node] + node.get("subs", []):
            _upsert_node_progress(current_user.id, history_entry.id, n["id"], "not_started")

    db.session.commit()
    session["current_roadmap_id"] = history_entry.id

    # Send email with PDF (optional — never blocks user)
    try:
        from mailer import send_roadmap_email
        from ai_generator import generate_pdf_bytes
        pdf_bytes = generate_pdf_bytes(roadmap)
        result = send_roadmap_email(
            to_email  = current_user.email,
            username  = current_user.username,
            roadmap   = roadmap,
            pdf_bytes = pdf_bytes,
            progress_map = {},
        )
        if result["success"]:
            flash(f"✅ Roadmap emailed to {current_user.email} with PDF attached!", "success")
        else:
            log.warning("[Email]: %s", result.get("error"))
    except Exception as e:
        log.warning("[Email error]: %s", e)

    return redirect(url_for("roadmap", roadmap_id=history_entry.id))


# ── ROADMAP VIEW ──────────────────────────────────────────────────────────────
@app.route("/roadmap/<int:roadmap_id>")
@login_required
def roadmap(roadmap_id):
    entry = RoadmapHistory.query.filter_by(
        id=roadmap_id, user_id=current_user.id      # ownership check
    ).first_or_404()

    roadmap_data, progress_map = _prepare_entry_roadmap(entry)
    db.session.commit()

    # Progress stats (skipped nodes excluded from denominator)
    all_node_ids = [
        n["id"] for n in roadmap_data.get("nodes", [])
        for n in [n] + n.get("subs", [])
    ]
    not_skipped  = [nid for nid in all_node_ids
                    if progress_map.get(nid, "not_started") != "skipped"]
    done_count   = sum(1 for nid in not_skipped
                       if progress_map.get(nid) == "done")
    total        = len(not_skipped)
    pct          = round((done_count / total * 100) if total else 0)

    return render_template(
        "roadmap.html",
        roadmap      = roadmap_data,
        progress_map = progress_map,
        done         = done_count,
        total        = total,
        pct          = pct,
        roadmap_id   = roadmap_id,
        entry        = entry,
    )


# ── HISTORY ───────────────────────────────────────────────────────────────────
@app.route("/history")
@login_required
def history():
    entries = RoadmapHistory.query.filter_by(user_id=current_user.id)\
                .order_by(RoadmapHistory.created_at.desc()).all()
    enriched = []
    for e in entries:
        _prepare_entry_roadmap(e)
        np = NodeProgress.query.filter_by(user_id=current_user.id, roadmap_id=e.id).all()
        if np:
            total = len([r for r in np if r.status != "skipped"])
            done  = len([r for r in np if r.status == "done"])
        else:
            prog  = Progress.query.filter_by(user_id=current_user.id, roadmap_id=e.id).all()
            total = len(prog)
            done  = sum(1 for p in prog if p.completed)
        pct = round((done / total * 100) if total else 0)
        enriched.append({"entry": e, "pct": pct, "done": done, "total": total})
    db.session.commit()
    return render_template("history.html", entries=enriched)


# ── SAVE PROGRESS (legacy AJAX — kept for old roadmaps) ───────────────────────
@app.route("/save_progress", methods=["POST"])
@login_required
def save_progress():
    data       = request.get_json(silent=True) or {}
    skill_name = data.get("skill_name")
    roadmap_id = data.get("roadmap_id")
    completed  = bool(data.get("completed", False))

    if not skill_name or roadmap_id is None:
        return jsonify({"success": False, "error": "Missing skill_name or roadmap_id"}), 400

    # Ownership check
    rm_entry = db.session.get(RoadmapHistory, roadmap_id)
    if not rm_entry or rm_entry.user_id != current_user.id:
        return jsonify({"success": False, "error": "Roadmap not found"}), 404

    row = Progress.query.filter_by(
        user_id=current_user.id, roadmap_id=roadmap_id, skill_name=skill_name
    ).first()
    if row:
        row.completed = completed
    else:
        db.session.add(Progress(
            user_id=current_user.id, roadmap_id=roadmap_id,
            skill_name=skill_name, completed=completed
        ))

    all_prog = Progress.query.filter_by(
        user_id=current_user.id, roadmap_id=roadmap_id
    ).all()
    total = len(all_prog)
    done  = sum(1 for p in all_prog if p.completed)
    pct   = round((done / total * 100) if total else 0)

    if pct == 100:
        rm_entry.status = "completed"

    roadmap_data = json.loads(rm_entry.roadmap_json)
    if "nodes" not in roadmap_data:
        roadmap_data = skills_to_nodes(roadmap_data)
    progress_map = _roadmap_progress_map(
        roadmap_id, current_user.id, roadmap_data
    )
    roadmap_data = _save_entry_schedule(
        rm_entry, roadmap_data, progress_map
    )
    db.session.commit()

    return jsonify({
        "success": True,
        "pct": pct,
        "done": done,
        "total": total,
        "duration": roadmap_data["duration"],
        "estimate": roadmap_data["schedule_estimate"],
    })


# ── DELETE ROADMAP ─────────────────────────────────────────────────────────────
@app.route("/delete_roadmap/<int:roadmap_id>", methods=["POST"])
@login_required
def delete_roadmap(roadmap_id):
    entry = RoadmapHistory.query.filter_by(
        id=roadmap_id, user_id=current_user.id      # ownership check (B5 fix)
    ).first_or_404()
    # Delete owned progress rows (user_id filter — B5 fix)
    Progress.query.filter_by(
        roadmap_id=roadmap_id, user_id=current_user.id
    ).delete()
    NodeProgress.query.filter_by(
        roadmap_id=roadmap_id, user_id=current_user.id
    ).delete()
    UserProject.query.filter_by(
        roadmap_id=roadmap_id, user_id=current_user.id
    ).delete()
    db.session.delete(entry)
    db.session.commit()
    flash("Roadmap deleted.", "info")
    return redirect(url_for("history"))


# ── API: GET ROADMAP DATA ─────────────────────────────────────────────────────
@app.route("/api/roadmap/<int:roadmap_id>")
@login_required
def api_get_roadmap(roadmap_id):
    """Return the roadmap JSON (new nodes format). Owner only."""
    entry = RoadmapHistory.query.filter_by(
        id=roadmap_id, user_id=current_user.id
    ).first()
    if not entry:
        return jsonify({"success": False, "error": "Roadmap not found"}), 404

    roadmap_data, _ = _prepare_entry_roadmap(entry)
    db.session.commit()

    return jsonify({"success": True, "roadmap": roadmap_data})


# ── API: NODE PROGRESS ────────────────────────────────────────────────────────
@app.route("/api/roadmap/<int:roadmap_id>/progress", methods=["GET", "POST"])
@login_required
def api_node_progress(roadmap_id):
    """
    GET  → {node_id: status} map for this user+roadmap.
    POST → {node_id, status}; status must be one of VALID_NODE_STATUSES.
           Returns updated {node_id: status, pct, done, total}.
    """
    entry = RoadmapHistory.query.filter_by(
        id=roadmap_id, user_id=current_user.id
    ).first()
    if not entry:
        return jsonify({"success": False, "error": "Roadmap not found"}), 404

    roadmap_data = json.loads(entry.roadmap_json)
    if "nodes" not in roadmap_data:
        roadmap_data = skills_to_nodes(roadmap_data)

    if request.method == "GET":
        rows = NodeProgress.query.filter_by(
            user_id=current_user.id, roadmap_id=roadmap_id
        ).all()
        progress_map = {r.node_id: r.status for r in rows}
        return jsonify({"success": True, "progress": progress_map})

    # POST
    data    = request.get_json(silent=True) or {}
    node_id = data.get("node_id", "").strip()
    status  = data.get("status", "").strip()

    if not node_id:
        return jsonify({"success": False, "error": "node_id is required"}), 400
    if status not in VALID_NODE_STATUSES:
        return jsonify({
            "success": False,
            "error": f"status must be one of: {sorted(VALID_NODE_STATUSES)}"
        }), 400

    # Verify node_id exists in this roadmap
    all_node_ids = {
        n["id"]
        for node in roadmap_data.get("nodes", [])
        for n in [node] + node.get("subs", [])
    }
    if node_id not in all_node_ids:
        return jsonify({"success": False, "error": "node_id not found in this roadmap"}), 400

    _upsert_node_progress(current_user.id, roadmap_id, node_id, status)

    # Recalculate progress (skipped excluded from denominator)
    rows = NodeProgress.query.filter_by(
        user_id=current_user.id, roadmap_id=roadmap_id
    ).all()
    progress_map = {r.node_id: r.status for r in rows}

    not_skipped = [nid for nid in all_node_ids
                   if progress_map.get(nid, "not_started") != "skipped"]
    done_count  = sum(1 for nid in not_skipped if progress_map.get(nid) == "done")
    total       = len(not_skipped)
    pct         = round((done_count / total * 100) if total else 0)

    if pct == 100 and entry.status != "completed":
        entry.status = "completed"

    roadmap_data = _save_entry_schedule(
        entry, roadmap_data, progress_map
    )
    estimate = roadmap_data["schedule_estimate"]
    db.session.commit()

    return jsonify({
        "success":  True,
        "node_id":  node_id,
        "status":   status,
        "pct":      pct,
        "done":     done_count,
        "total":    total,
        "duration": roadmap_data["duration"],
        "pace":     roadmap_data["pace"],
        "hours_per_day": roadmap_data["hours_per_day"],
        "estimate": estimate,
    })


@app.route("/api/roadmap/<int:roadmap_id>/pace", methods=["POST"])
@login_required
def api_update_roadmap_pace(roadmap_id):
    entry = RoadmapHistory.query.filter_by(
        id=roadmap_id, user_id=current_user.id
    ).first()
    if not entry:
        return jsonify({"success": False, "error": "Roadmap not found"}), 404

    data = request.get_json(silent=True) or {}
    pace = data.get("pace")
    try:
        hours_per_day = hours_for_pace(pace)
    except ValueError:
        return jsonify({
            "success": False,
            "error": "Pace must be Light, Regular, or Intensive.",
        }), 400

    roadmap_data = json.loads(entry.roadmap_json)
    if "nodes" not in roadmap_data:
        roadmap_data = skills_to_nodes(roadmap_data)
    progress_map = _roadmap_progress_map(
        roadmap_id, current_user.id, roadmap_data
    )
    roadmap_data = _save_entry_schedule(
        entry, roadmap_data, progress_map, hours_per_day
    )
    db.session.commit()

    return jsonify({
        "success": True,
        "pace": roadmap_data["pace"],
        "hours_per_day": roadmap_data["hours_per_day"],
        "duration": roadmap_data["duration"],
        "estimate": roadmap_data["schedule_estimate"],
    })


@app.route("/api/roadmap/<int:roadmap_id>/coach/weekly-plan", methods=["GET", "POST"])
@login_required
def api_weekly_study_plan(roadmap_id):
    from study_coach import (
        WeeklyPlanError,
        WeeklyPlanValidationError,
        build_study_context,
        generate_weekly_plan,
        validate_weekly_plan,
    )

    entry = RoadmapHistory.query.filter_by(
        id=roadmap_id, user_id=current_user.id
    ).first()
    if not entry:
        return jsonify({"success": False, "error": "Roadmap not found"}), 404

    if request.method == "GET":
        saved = StudySchedule.query.filter_by(
            user_id=current_user.id, roadmap_id=roadmap_id
        ).order_by(StudySchedule.approved_at.desc(), StudySchedule.id.desc()).first()
        return jsonify({
            "success": True,
            "schedule": json.loads(saved.schedule_json) if saved else None,
        })

    try:
        context = build_study_context(entry, current_user.id)
    except WeeklyPlanError as error:
        return jsonify({"success": False, "error": str(error)}), 409

    try:
        draft = generate_weekly_plan(context)
        # Always validate the final model output on the server, regardless of tool use.
        schedule = validate_weekly_plan(draft, context)
    except WeeklyPlanValidationError as error:
        return jsonify({"success": False, "error": f"Generated schedule is invalid: {error}"}), 502
    except Exception as error:
        log.exception("[study_coach_preview]: %s", error)
        return jsonify({"success": False, "error": "Study coach is unavailable. Please try again."}), 503

    return jsonify({"success": True, "schedule": schedule})


@app.route("/api/roadmap/<int:roadmap_id>/coach/weekly-plan/approve", methods=["POST"])
@login_required
def api_approve_weekly_study_plan(roadmap_id):
    from study_coach import (
        WeeklyPlanError,
        WeeklyPlanValidationError,
        build_study_context,
        validate_weekly_plan,
    )

    entry = RoadmapHistory.query.filter_by(
        id=roadmap_id, user_id=current_user.id
    ).first()
    if not entry:
        return jsonify({"success": False, "error": "Roadmap not found"}), 404

    data = request.get_json(silent=True) or {}
    if "schedule" not in data:
        return jsonify({"success": False, "error": "A schedule is required"}), 400

    try:
        context = build_study_context(entry, current_user.id)
    except WeeklyPlanError as error:
        return jsonify({"success": False, "error": str(error)}), 409
    try:
        schedule = validate_weekly_plan(data["schedule"], context)
    except WeeklyPlanValidationError as error:
        return jsonify({"success": False, "error": str(error)}), 400

    saved = StudySchedule(
        user_id=current_user.id,
        roadmap_id=roadmap_id,
        schedule_json=json.dumps(schedule),
    )
    db.session.add(saved)
    db.session.commit()
    return jsonify({"success": True, "schedule": schedule}), 201


# ── API: PROJECT SUGGESTIONS & USER PROJECTS ─────────────────────────────────
@app.route("/api/roadmap/<int:roadmap_id>/projects/<string:node_id>", methods=["GET", "POST"])
@login_required
def api_node_projects(roadmap_id, node_id):
    """
    GET: Return project suggestions for this node or level capstone, merged with user's saved status.
    POST: Save user's progress or GitHub URL on a project suggestion (project_index: 0, 1, 2).
    """
    from project_generator import get_or_generate_project_suggestions

    # IDOR check: ensure current user owns this roadmap
    entry = RoadmapHistory.query.filter_by(
        id=roadmap_id, user_id=current_user.id
    ).first()
    if not entry:
        return jsonify({"success": False, "error": "Roadmap not found"}), 404

    roadmap_data = json.loads(entry.roadmap_json)
    if "nodes" not in roadmap_data:
        roadmap_data = skills_to_nodes(roadmap_data)

    career = roadmap_data.get("career", entry.goal or "Career Track")

    # Locate the node or check if it's a level capstone (e.g. node_id starts with "capstone-" or "level-capstone-")
    node_title = ""
    level_name = "Core"
    sub_topics = []
    is_capstone = False

    if node_id.startswith("capstone-") or node_id.startswith("level-capstone-"):
        is_capstone = True
        # Extract level name or index if available
        parts = node_id.split("-")
        level_name = parts[-1].capitalize() if len(parts) > 1 else "Overall"
        node_title = f"{level_name} Capstone Project"
    else:
        # Search nodes and subs
        target_node = None
        for n in roadmap_data.get("nodes", []):
            if n.get("id") == node_id:
                target_node = n
                level_name = n.get("time", "Core")
                break
            for s in n.get("subs", []):
                if s.get("id") == node_id:
                    target_node = s
                    level_name = n.get("t", "Core")
                    break
            if target_node:
                break

        if not target_node:
            return jsonify({"success": False, "error": "Node not found in this roadmap"}), 404

        node_title = target_node.get("t", node_id)
        sub_topics = [s.get("t") for s in target_node.get("subs", []) if isinstance(s, dict) and s.get("t")]

    if request.method == "GET":
        suggestions_data = get_or_generate_project_suggestions(
            career=career,
            level=level_name,
            node_title=node_title,
            is_capstone=is_capstone,
            sub_topics=sub_topics
        )

        projects_list = suggestions_data.get("projects", [])

        # Fetch existing UserProject rows for this user, roadmap, and node
        user_rows = UserProject.query.filter_by(
            user_id=current_user.id,
            roadmap_id=roadmap_id,
            node_id=node_id
        ).all()
        user_state_map = {r.project_index: r for r in user_rows}

        # Merge user progress into each project
        merged_projects = []
        for idx, p in enumerate(projects_list):
            p_copy = dict(p)
            p_copy["index"] = idx
            user_rec = user_state_map.get(idx)
            p_copy["status"] = user_rec.status if user_rec else "not_started"
            p_copy["github_url"] = user_rec.github_url if user_rec else ""
            merged_projects.append(p_copy)

        return jsonify({
            "success": True,
            "career": career,
            "level": level_name,
            "node_id": node_id,
            "node_title": node_title,
            "is_capstone": is_capstone,
            "source": suggestions_data.get("source", "ai"),
            "projects": merged_projects
        })

    elif request.method == "POST":
        data = request.get_json(silent=True) or {}
        try:
            project_index = int(data.get("project_index", -1))
        except (ValueError, TypeError):
            return jsonify({"success": False, "error": "Invalid project_index"}), 400

        if project_index not in (0, 1, 2):
            return jsonify({"success": False, "error": "project_index must be 0, 1, or 2"}), 400

        status = data.get("status")
        github_url = data.get("github_url")

        # Find or create UserProject
        user_proj = UserProject.query.filter_by(
            user_id=current_user.id,
            roadmap_id=roadmap_id,
            node_id=node_id,
            project_index=project_index
        ).first()

        if not user_proj:
            user_proj = UserProject(
                user_id=current_user.id,
                roadmap_id=roadmap_id,
                node_id=node_id,
                project_index=project_index,
                status="not_started",
                github_url=""
            )
            db.session.add(user_proj)

        if status is not None:
            if status not in VALID_PROJECT_STATUSES:
                return jsonify({
                    "success": False,
                    "error": f"status must be one of: {sorted(VALID_PROJECT_STATUSES)}"
                }), 400
            user_proj.status = status

        if github_url is not None:
            g_url = github_url.strip()
            if g_url:
                # Validate GitHub URL format
                if not re.match(r"^https://github\.com/[A-Za-z0-9_.\-]+/[A-Za-z0-9_.\-]+/?$", g_url):
                    return jsonify({
                        "success": False,
                        "error": "github_url must be a valid GitHub repository URL (e.g. https://github.com/username/repo)"
                    }), 400
                if len(g_url) > 500:
                    return jsonify({"success": False, "error": "github_url too long"}), 400
                user_proj.github_url = g_url
            else:
                user_proj.github_url = ""

        db.session.commit()

        return jsonify({
            "success": True,
            "project_index": project_index,
            "status": user_proj.status,
            "github_url": user_proj.github_url
        })


@app.route("/api/roadmap/<int:roadmap_id>/user-projects", methods=["GET"])
@login_required
def api_get_all_user_projects(roadmap_id):
    """Return all projects with status or github_url saved by the current user for this roadmap."""
    entry = RoadmapHistory.query.filter_by(
        id=roadmap_id, user_id=current_user.id
    ).first()
    if not entry:
        return jsonify({"success": False, "error": "Roadmap not found"}), 404

    user_rows = UserProject.query.filter_by(
        user_id=current_user.id,
        roadmap_id=roadmap_id
    ).all()

    results = []
    for r in user_rows:
        results.append({
            "node_id": r.node_id,
            "project_index": r.project_index,
            "status": r.status,
            "github_url": r.github_url,
            "updated_at": r.updated_at.isoformat() if r.updated_at else None
        })

    return jsonify({
        "success": True,
        "roadmap_id": roadmap_id,
        "projects": results
    })


def _upsert_node_progress(user_id: int, roadmap_id: int, node_id: str, status: str):
    """Insert or update a NodeProgress row."""
    row = NodeProgress.query.filter_by(
        user_id=user_id, roadmap_id=roadmap_id, node_id=node_id
    ).first()
    if row:
        row.status = status
    else:
        db.session.add(NodeProgress(
            user_id=user_id, roadmap_id=roadmap_id, node_id=node_id, status=status
        ))


# ── AI CHAT — GENERAL ─────────────────────────────────────────────────────────
@app.route("/chat")
@login_required
def chat_page():
    return render_template("chat.html")


@app.route("/chat/general", methods=["POST"])
@login_required
def chat_general():
    from chat import general_chat
    data    = request.get_json(silent=True) or {}
    message = data.get("message", "").strip()
    history = data.get("history", [])
    if not message:
        return jsonify({"success": False, "error": "Empty message"})
    if len(message) > 2000:
        return jsonify({"success": False, "error": "Message too long (max 2000 chars)"}), 400
    try:
        response = general_chat(message, history)
        return jsonify({"success": True, "response": response})
    except Exception as e:
        log.error("[chat_general]: %s", e)
        return jsonify({"success": False, "error": "AI assistant is unavailable. Please try again."}), 503


@app.route("/chat/roadmap", methods=["POST"])
@login_required
def chat_roadmap():
    from chat import roadmap_chat
    data       = request.get_json(silent=True) or {}
    message    = data.get("message", "").strip()
    roadmap_id = data.get("roadmap_id")
    history    = data.get("history", [])

    if not message:
        return jsonify({"success": False, "error": "Empty message"})
    if len(message) > 2000:
        return jsonify({"success": False, "error": "Message too long"}), 400

    entry = RoadmapHistory.query.filter_by(
        id=roadmap_id, user_id=current_user.id
    ).first()
    if not entry:
        return jsonify({"success": False, "error": "Roadmap not found"}), 404

    roadmap_data = json.loads(entry.roadmap_json)
    if "nodes" not in roadmap_data:
        roadmap_data = skills_to_nodes(roadmap_data)

    # Build progress_map for chat context
    np_rows = NodeProgress.query.filter_by(
        user_id=current_user.id, roadmap_id=roadmap_id
    ).all()
    progress_map = {r.node_id: r.status for r in np_rows}

    try:
        response = roadmap_chat(message, roadmap_data, progress_map, history)
        return jsonify({"success": True, "response": response})
    except Exception as e:
        log.error("[chat_roadmap]: %s", e)
        return jsonify({"success": False, "error": "AI assistant is unavailable. Please try again."}), 503


# ── RESEND EMAIL ──────────────────────────────────────────────────────────────
@app.route("/send_email/<int:roadmap_id>", methods=["POST"])
@login_required
def send_email(roadmap_id):
    entry = RoadmapHistory.query.filter_by(
        id=roadmap_id, user_id=current_user.id
    ).first_or_404()
    roadmap_data = json.loads(entry.roadmap_json)
    if "nodes" not in roadmap_data:
        roadmap_data = skills_to_nodes(roadmap_data)
    try:
        from mailer import send_roadmap_email
        from ai_generator import generate_pdf_bytes
        # Load progress for the PDF
        np_rows = NodeProgress.query.filter_by(
            user_id=current_user.id, roadmap_id=roadmap_id
        ).all()
        progress_map = {r.node_id: r.status for r in np_rows}
        if not np_rows:
            progress_map = _roadmap_progress_map(
                roadmap_id, current_user.id, roadmap_data
            )
        roadmap_data = _save_entry_schedule(
            entry, roadmap_data, progress_map
        )
        db.session.commit()
        roadmap_data["_roadmap_id"] = roadmap_id
        roadmap_data["_user_id"] = current_user.id
        pdf_bytes = generate_pdf_bytes(roadmap_data, progress_map)
        result = send_roadmap_email(
            to_email  = current_user.email,
            username  = current_user.username,
            roadmap   = roadmap_data,
            pdf_bytes = pdf_bytes,
            progress_map = progress_map,
        )
        if result["success"]:
            flash(f"📧 Roadmap PDF sent to {current_user.email}!", "success")
        else:
            flash(f"Email failed: {result['error']}", "error")
    except Exception as e:
        log.error("[send_email]: %s", e)
        flash(f"Email error: {e}", "error")
    return redirect(url_for("roadmap", roadmap_id=roadmap_id))


# ── PDF EXPORT ────────────────────────────────────────────────────────────────
@app.route("/download_pdf/<int:roadmap_id>")
@login_required
def download_pdf(roadmap_id):
    from ai_generator import generate_pdf
    entry = RoadmapHistory.query.filter_by(
        id=roadmap_id, user_id=current_user.id
    ).first_or_404()
    roadmap_data = json.loads(entry.roadmap_json)
    if "nodes" not in roadmap_data:
        roadmap_data = skills_to_nodes(roadmap_data)
    # Load progress
    np_rows = NodeProgress.query.filter_by(
        user_id=current_user.id, roadmap_id=roadmap_id
    ).all()
    progress_map = {r.node_id: r.status for r in np_rows}
    if not np_rows:
        progress_map = _roadmap_progress_map(
            roadmap_id, current_user.id, roadmap_data
        )
    roadmap_data = _save_entry_schedule(entry, roadmap_data, progress_map)
    db.session.commit()
    # Inject user/roadmap ids for the PDF's Projects section
    roadmap_data["_roadmap_id"] = roadmap_id
    roadmap_data["_user_id"] = current_user.id
    return generate_pdf(roadmap_data, progress_map)


# ── ENTRY POINT ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    debug = os.environ.get("DEBUG", "false").lower() == "true"
    app.run(debug=debug)
