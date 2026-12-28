"""
Comprehensive test suite for PathForge AI
Covers:
  - Validator (validate_and_repair_ai_roadmap)
  - Planner routing & strict matcher
  - AI DB Cache hit/miss
  - Auth (register, login, wrong password, logout, open redirect protection)
  - Ownership & IDOR protection across all routes
  - Progress API (/api/roadmap/<id>/progress)
  - PDF & Email builders
"""

import json
import pytest
from app import app, db
from models import User, RoadmapHistory, NodeProgress, Progress, CachedRoadmap, StudySchedule, SkillQuizAttempt
from converters import validate_and_repair_ai_roadmap, skills_to_nodes
from planner import _find_manual_key, get_roadmap
from roadmaps import FRONTEND
from ai_generator import generate_pdf_bytes, generate_pdf
from mailer import send_roadmap_email, _build_html_body
from roadmap_schedule import apply_schedule_estimate, calculate_roadmap_schedule
from werkzeug.security import generate_password_hash


@pytest.fixture
def client():
    app.config["TESTING"] = True
    app.config["WTF_CSRF_ENABLED"] = False
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client


@pytest.fixture
def users(client):
    with app.app_context():
        # User 1
        u1 = User.query.filter_by(username="alice").first()
        if not u1:
            u1 = User(username="alice", email="alice@test.com", password=generate_password_hash("Secret123!"))
            db.session.add(u1)
        # User 2
        u2 = User.query.filter_by(username="bob").first()
        if not u2:
            u2 = User(username="bob", email="bob@test.com", password=generate_password_hash("Secret123!"))
            db.session.add(u2)
        db.session.commit()
        return {"alice_id": u1.id, "bob_id": u2.id}


@pytest.fixture
def alice_roadmap(users):
    with app.app_context():
        rm = RoadmapHistory.query.filter_by(user_id=users["alice_id"], goal="Frontend Developer").first()
        if not rm:
            rm = RoadmapHistory(
                user_id=users["alice_id"],
                goal="Frontend Developer",
                level="Beginner",
                duration="3 months",
                hours_per_day=2,
                source="curated",
                roadmap_json=json.dumps(FRONTEND["beginner"]),
                status="active",
            )
            db.session.add(rm)
            db.session.commit()
        return rm.id


# ── 1. VALIDATOR TESTS ────────────────────────────────────────────────────────

def test_validator_valid_schema():
    raw = {
        "career": "Robotics Engineer",
        "level": "Beginner",
        "duration": "never",
        "hours_per_day": 8,
        "nodes": [
            {
                "id": "rob-1",
                "t": "Kinematics",
                "time": "2 weeks",
                "d": "Forward and inverse kinematics",
                "res": [["ROS Docs", "https://docs.ros.org"]],
                "subs": [
                    {"id": "rob-1-1", "t": "DH Parameters", "time": "1 week", "d": "Matrix calc", "res": []}
                ],
            }
        ],
    }
    validated = validate_and_repair_ai_roadmap(raw, "Robotics Engineer", "Beginner", "3 months", 2)
    assert validated["career"] == "Robotics Engineer"
    assert validated["duration"] == "3 months"
    assert validated["hours_per_day"] == 2
    assert len(validated["nodes"]) == 1
    assert validated["nodes"][0]["res"][0][1] == "https://docs.ros.org"


def test_validator_strips_insecure_urls():
    raw = {
        "career": "Testing",
        "level": "Beginner",
        "duration": "3 months",
        "hours_per_day": 2,
        "nodes": [
            {
                "id": "n1",
                "t": "Topic",
                "res": [
                    ["Secure", "https://secure.org"],
                    ["Insecure", "http://insecure.org"],
                    ["Bad Scheme", "javascript:alert(1)"],
                ],
                "subs": [],
            }
        ],
    }
    validated = validate_and_repair_ai_roadmap(raw, "Testing", "Beginner", "3 months", 2)
    res_list = validated["nodes"][0]["res"]
    assert len(res_list) == 1
    assert res_list[0][1] == "https://secure.org"


def test_validator_rejects_empty_or_non_dict():
    with pytest.raises(ValueError):
        validate_and_repair_ai_roadmap("not a dict", "Goal", "Beginner", "3 months", 2)

    with pytest.raises(ValueError):
        validate_and_repair_ai_roadmap({"nodes": []}, "Goal", "Beginner", "3 months", 2)


def test_validator_skips_malformed_node_entries():
    validated = validate_and_repair_ai_roadmap(
        {
            "nodes": [
                "malformed node",
                {"id": "valid", "t": "Valid topic", "subs": "malformed"},
            ]
        },
        "Goal",
        "Beginner",
        "3 months",
        2,
    )
    assert len(validated["nodes"]) == 1
    assert validated["nodes"][0]["id"] == "valid"
    assert validated["nodes"][0]["subs"] == []


# ── 2. PLANNER ROUTING TESTS ──────────────────────────────────────────────────

def test_planner_curated_matching():
    # Exact match
    assert _find_manual_key("frontend") == "frontend"
    # Case insensitive
    assert _find_manual_key("Frontend Developer") is not None
    # Alias
    assert _find_manual_key("machine learning") == "machine learning"
    assert _find_manual_key("arvr") == "arvr"
    # Substring false positive protection
    assert _find_manual_key("ios-app-maker-xyz") is None
    assert _find_manual_key("ai-fantasy-game") is None


def test_planner_loads_curated_without_ai():
    rm = get_roadmap("Backend Developer", "intermediate")
    assert rm["source"] == "curated"
    assert len(rm["nodes"]) > 0
    assert "career" in rm


def test_generate_form_uses_named_pace_without_duration_or_hours_sliders(client, users):
    client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"})
    response = client.get("/generate")
    assert response.status_code == 200
    assert b'name="pace"' in response.data
    assert b'value="regular" selected' in response.data
    assert b'duration-slider' not in response.data
    assert b'hours-slider' not in response.data


def test_fixed_topic_estimate_doubles_on_light_and_persists_pace(client, users):
    from datetime import date

    roadmap = {
        "career": "Pace Calculation Regression",
        "level": "Beginner",
        "source": "curated",
        "nodes": [{
            "id": "pace-topic",
            "t": "Fixed workload",
            "time": "4 weeks",
            "subs": [],
        }],
    }
    regular = calculate_roadmap_schedule(roadmap, {}, 2, today=date(2026, 1, 1))
    light = calculate_roadmap_schedule(roadmap, {}, 1, today=date(2026, 1, 1))
    assert regular["remaining_hours"] == light["remaining_hours"] == 56
    assert light["duration_days"] == 2 * regular["duration_days"]
    assert light["duration_weeks"] == 2 * regular["duration_weeks"]
    assert apply_schedule_estimate(roadmap, {}, 1)["duration"] == "8 weeks"

    with app.app_context():
        entry = RoadmapHistory(
            user_id=users["alice_id"],
            goal="Pace Calculation Regression",
            level="Beginner",
            duration=regular["duration"],
            hours_per_day=2,
            source="curated",
            roadmap_json=json.dumps({**roadmap, "duration": regular["duration"], "hours_per_day": 2}),
            status="active",
        )
        db.session.add(entry)
        db.session.commit()
        roadmap_id = entry.id

    client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"})
    light_response = client.post(
        f"/api/roadmap/{roadmap_id}/pace", json={"pace": "light"}
    )
    assert light_response.status_code == 200
    light_data = light_response.get_json()
    assert light_data["estimate"]["duration"] == "8 weeks"
    assert light_data["estimate"]["remaining_hours"] == 56

    with app.app_context():
        entry = db.session.get(RoadmapHistory, roadmap_id)
        assert entry.hours_per_day == 1
        assert entry.duration == "8 weeks"
        saved = json.loads(entry.roadmap_json)
        assert saved["hours_per_day"] == 1
        assert saved["nodes"][0]["time"] == "4 weeks"
        from study_coach import build_study_context
        assert build_study_context(entry, users["alice_id"])["hours_per_day"] == 1

    invalid_response = client.post(
        f"/api/roadmap/{roadmap_id}/pace", json={"pace": "extreme"}
    )
    assert invalid_response.status_code == 400

    regular_response = client.post(
        f"/api/roadmap/{roadmap_id}/pace", json={"pace": "regular"}
    )
    assert regular_response.status_code == 200
    regular_data = regular_response.get_json()
    assert regular_data["estimate"]["duration"] == "4 weeks"
    assert regular_data["estimate"]["remaining_hours"] == 56

    with app.app_context():
        entry = db.session.get(RoadmapHistory, roadmap_id)
        db.session.delete(entry)
        db.session.commit()


def test_email_summary_uses_shared_schedule_estimate():
    from datetime import date

    estimate = apply_schedule_estimate(
        {
            "career": "Email Estimate",
            "level": "Beginner",
            "nodes": [{"id": "topic", "t": "Topic", "time": "4 weeks", "subs": []}],
        },
        {},
        1,
        today=date(2026, 1, 1),
    )
    body = _build_html_body(estimate, "Alice")
    assert "8 weeks" in body
    assert "Light" in body
    assert "Finish: Feb 26, 2026" in body


def test_topic_estimates_exclude_done_and_skipped_and_default_unknown_times():
    from datetime import date

    roadmap = {
        "nodes": [
            {
                "id": "module",
                "t": "Module",
                "time": "4 weeks",
                "subs": [
                    {"id": "done-sub", "t": "Done", "time": "1 week"},
                    {"id": "skip-sub", "t": "Skipped", "time": "3 weeks"},
                ],
            },
            {"id": "unknown", "t": "Unknown", "time": ""},
            {"id": "ongoing", "t": "Ongoing", "time": "Ongoing"},
        ],
    }
    estimate = calculate_roadmap_schedule(
        roadmap,
        {"done-sub": "done", "skip-sub": "skipped"},
        2,
        today=date(2026, 1, 1),
    )
    assert estimate["topics"][0]["total_hours"] == 56
    assert estimate["topics"][0]["remaining_hours"] == 0
    assert estimate["topics"][1]["remaining_hours"] == 28
    assert estimate["topics"][2]["remaining_hours"] == 28


# ── 3. AUTH & SECURITY TESTS ──────────────────────────────────────────────────

def test_auth_login_logout(client, users):
    # Wrong password
    res = client.post("/login", data={"email": "alice@test.com", "password": "WrongPassword"})
    assert res.status_code == 200
    assert b"Invalid email or password" in res.data

    # Correct password
    res = client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"}, follow_redirects=True)
    assert res.status_code == 200
    assert b"Welcome back, alice!" in res.data or b"Dashboard" in res.data

    # Logout
    res = client.post("/logout", follow_redirects=True)
    assert res.status_code == 200
    assert b"logged out" in res.data


def test_open_redirect_protection(client):
    client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"})
    # Attempt redirect to external site
    res = client.get("/login?next=https://malicious.com")
    assert "https://malicious.com" not in res.headers.get("Location", "")


def test_csrf_rejects_missing_token_and_accepts_form_and_fetch_tokens(client, users, alice_roadmap, monkeypatch):
    import re

    monkeypatch.setitem(app.config, "WTF_CSRF_ENABLED", True)

    login_page = client.get("/login")
    token_match = re.search(rb'<meta name="csrf-token" content="([^"]+)"', login_page.data)
    assert token_match
    form_token = token_match.group(1).decode()

    credentials = {"email": "alice@test.com", "password": "Secret123!"}
    rejected = client.post("/login", data=credentials)
    assert rejected.status_code == 400

    accepted = client.post("/login", data={**credentials, "csrf_token": form_token})
    assert accepted.status_code == 302

    roadmap_page = client.get(f"/roadmap/{alice_roadmap}")
    api_token_match = re.search(rb'<meta name="csrf-token" content="([^"]+)"', roadmap_page.data)
    assert api_token_match
    api_token = api_token_match.group(1).decode()

    rejected_api = client.post("/save_progress", json={
        "skill_name": "csrf-protected-skill",
        "roadmap_id": alice_roadmap,
        "completed": True,
    })
    assert rejected_api.status_code == 400

    accepted_api = client.post(
        "/save_progress",
        json={
            "skill_name": "csrf-protected-skill",
            "roadmap_id": alice_roadmap,
            "completed": True,
        },
        headers={"X-CSRFToken": api_token},
    )
    assert accepted_api.status_code == 200


# ── 4. OWNERSHIP & IDOR TESTS ─────────────────────────────────────────────────

def test_idor_protection_view_roadmap(client, alice_roadmap):
    # Log in as Bob
    client.post("/login", data={"email": "bob@test.com", "password": "Secret123!"})

    # Bob tries to access Alice's roadmap
    res = client.get(f"/roadmap/{alice_roadmap}")
    assert res.status_code == 404

    # Bob tries to download Alice's PDF
    res = client.get(f"/download_pdf/{alice_roadmap}")
    assert res.status_code == 404

    # Bob tries to send Alice's email
    res = client.post(f"/send_email/{alice_roadmap}")
    assert res.status_code == 404

    # Bob tries to access Alice's API roadmap
    res = client.get(f"/api/roadmap/{alice_roadmap}")
    assert res.status_code == 404

    # Bob tries to update Alice's progress
    res = client.post(f"/api/roadmap/{alice_roadmap}/progress", json={"node_id": "fe-b-0", "status": "done"})
    assert res.status_code == 404

    # Bob tries to change Alice's saved pace
    res = client.post(f"/api/roadmap/{alice_roadmap}/pace", json={"pace": "light"})
    assert res.status_code == 404

    # Bob tries to delete Alice's roadmap
    res = client.post(f"/delete_roadmap/{alice_roadmap}")
    assert res.status_code == 404


def test_idor_protection_legacy_progress_and_roadmap_chat(client, users, alice_roadmap, monkeypatch):
    """Non-owners cannot update legacy progress or use roadmap chat."""
    import chat as chat_module

    client.post("/login", data={"email": "bob@test.com", "password": "Secret123!"})
    monkeypatch.setattr(chat_module, "roadmap_chat", lambda *args: "should not be called")

    res = client.post("/save_progress", json={
        "skill_name": "HTML",
        "roadmap_id": alice_roadmap,
        "completed": True,
    })
    assert res.status_code == 404

    res = client.post("/chat/roadmap", json={
        "message": "What should I study next?",
        "roadmap_id": alice_roadmap,
    })
    assert res.status_code == 404

    with app.app_context():
        assert Progress.query.filter_by(
            user_id=users["bob_id"], roadmap_id=alice_roadmap
        ).count() == 0


# ── 5. PROGRESS API TESTS ─────────────────────────────────────────────────────

def test_progress_api_lifecycle(client, alice_roadmap):
    # Log in as Alice (owner)
    client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"})

    # GET progress
    res = client.get(f"/api/roadmap/{alice_roadmap}/progress")
    assert res.status_code == 200
    assert res.get_json()["success"] is True

    # POST invalid enum status
    res = client.post(f"/api/roadmap/{alice_roadmap}/progress", json={"node_id": "fe-b-0", "status": "invalid"})
    assert res.status_code == 400

    # POST invalid node_id
    res = client.post(f"/api/roadmap/{alice_roadmap}/progress", json={"node_id": "nonexistent-id", "status": "done"})
    assert res.status_code == 400

    # POST valid update
    res = client.post(f"/api/roadmap/{alice_roadmap}/progress", json={"node_id": "fe-b-0", "status": "in_progress"})
    assert res.status_code == 200
    data = res.get_json()
    assert data["success"] is True
    assert data["status"] == "in_progress"

    # POST mark done
    res = client.post(f"/api/roadmap/{alice_roadmap}/progress", json={"node_id": "fe-b-0", "status": "done"})
    assert res.status_code == 200
    assert res.get_json()["status"] == "done"
    assert res.get_json()["done"] >= 1


def _weekly_schedule(node_id, minutes=60):
    return {
        "days": [
            {
                "day": day,
                "items": ([{
                    "node_id": node_id,
                    "activity": "Review the topic and complete a short exercise.",
                    "minutes": minutes,
                }] if day == "Monday" else []),
            }
            for day in ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
        ]
    }


def test_study_coach_preview_always_validates_final_model_output(client, users, alice_roadmap, monkeypatch):
    """Reject an invalid final schedule even when the model never calls its validation tool."""
    from types import SimpleNamespace
    import study_coach

    client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"})
    with app.app_context():
        entry = db.session.get(RoadmapHistory, alice_roadmap)
        context = study_coach.build_study_context(entry, users["alice_id"])
    node_id = next(topic["node_id"] for topic in context["topics"] if topic["status"] not in ("done", "skipped"))
    invalid_schedule = _weekly_schedule(node_id=node_id, minutes=121)
    fake_response = SimpleNamespace(choices=[SimpleNamespace(
        message=SimpleNamespace(content=json.dumps(invalid_schedule), tool_calls=[])
    )])
    fake_client = SimpleNamespace(chat=SimpleNamespace(
        completions=SimpleNamespace(create=lambda **kwargs: fake_response)
    ))
    monkeypatch.setattr(study_coach, "_get_client", lambda: fake_client)
    with app.app_context():
        initial_count = StudySchedule.query.filter_by(
            user_id=users["alice_id"], roadmap_id=alice_roadmap
        ).count()

    response = client.post(f"/api/roadmap/{alice_roadmap}/coach/weekly-plan", json={})

    assert response.status_code == 502
    assert "exceeds" in response.get_json()["error"]
    with app.app_context():
        assert StudySchedule.query.filter_by(
            user_id=users["alice_id"], roadmap_id=alice_roadmap
        ).count() == initial_count


def test_study_coach_approval_revalidates_and_saves_only_valid_schedule(client, users, alice_roadmap):
    from study_coach import build_study_context

    client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"})
    page = client.get(f"/roadmap/{alice_roadmap}")
    assert page.status_code == 200
    assert b"AI Study Coach" in page.data
    endpoint = f"/api/roadmap/{alice_roadmap}/coach/weekly-plan/approve"

    with app.app_context():
        entry = db.session.get(RoadmapHistory, alice_roadmap)
        context = build_study_context(entry, users["alice_id"])
        initial_count = StudySchedule.query.filter_by(
            user_id=users["alice_id"], roadmap_id=alice_roadmap
        ).count()
    node_id = next(topic["node_id"] for topic in context["topics"] if topic["status"] not in ("done", "skipped"))

    invalid = client.post(endpoint, json={"schedule": _weekly_schedule(node_id="unknown-node")})
    assert invalid.status_code == 400
    with app.app_context():
        assert StudySchedule.query.filter_by(
            user_id=users["alice_id"], roadmap_id=alice_roadmap
        ).count() == initial_count

    schedule = _weekly_schedule(node_id=node_id)
    approved = client.post(endpoint, json={"schedule": schedule})
    assert approved.status_code == 201
    assert approved.get_json()["schedule"]["days"][0]["items"][0]["topic"]

    saved = client.get(f"/api/roadmap/{alice_roadmap}/coach/weekly-plan")
    assert saved.status_code == 200
    assert saved.get_json()["schedule"] == approved.get_json()["schedule"]
    with app.app_context():
        assert StudySchedule.query.filter_by(
            user_id=users["alice_id"], roadmap_id=alice_roadmap
        ).count() == initial_count + 1


def test_study_coach_tool_loop_is_limited_to_five_calls():
    from types import SimpleNamespace
    from study_coach import MAX_TOOL_CALLS, WeeklyPlanError, generate_weekly_plan

    call = SimpleNamespace(
        id="context-call",
        function=SimpleNamespace(name="get_study_context", arguments="{}"),
    )
    fake_response = SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(
        content=None, tool_calls=[call]
    ))])
    fake_client = SimpleNamespace(chat=SimpleNamespace(
        completions=SimpleNamespace(create=lambda **kwargs: fake_response)
    ))
    context = {"goal": "Test", "level": "Beginner", "hours_per_day": 2, "topics": []}

    with pytest.raises(WeeklyPlanError, match=str(MAX_TOOL_CALLS)):
        generate_weekly_plan(context, client=fake_client)


def test_study_coach_runs_read_and_validation_tools_before_final_response():
    from types import SimpleNamespace
    from study_coach import generate_weekly_plan

    schedule = _weekly_schedule(node_id="topic-1")

    def tool_call(call_id, name, arguments):
        return SimpleNamespace(
            id=call_id,
            function=SimpleNamespace(name=name, arguments=json.dumps(arguments)),
        )

    responses = [
        SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(
            content=None,
            tool_calls=[tool_call("read-1", "get_study_context", {})],
        ))]),
        SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(
            content=None,
            tool_calls=[tool_call("validate-1", "validate_weekly_plan", {"schedule": schedule})],
        ))]),
        SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(
            content=json.dumps(schedule), tool_calls=[]
        ))]),
    ]
    request_messages = []

    def create(**kwargs):
        request_messages.append(kwargs["messages"])
        return responses.pop(0)

    fake_client = SimpleNamespace(chat=SimpleNamespace(
        completions=SimpleNamespace(create=create)
    ))
    context = {
        "goal": "Test",
        "level": "Beginner",
        "hours_per_day": 2,
        "topics": [{"node_id": "topic-1", "title": "Foundations", "status": "not_started"}],
    }

    result = generate_weekly_plan(context, client=fake_client)

    assert result == schedule
    assert len(request_messages) == 3
    assert request_messages[-1][-1]["role"] == "tool"


def test_study_coach_parses_markdown_fenced_final_response():
    from types import SimpleNamespace
    from study_coach import generate_weekly_plan

    schedule = _weekly_schedule(node_id="topic-1")
    response = SimpleNamespace(choices=[SimpleNamespace(
        finish_reason="stop",
        message=SimpleNamespace(
            content=f"```json\n{json.dumps(schedule)}\n```",
            tool_calls=[],
        ),
    )])
    fake_client = SimpleNamespace(chat=SimpleNamespace(
        completions=SimpleNamespace(create=lambda **kwargs: response)
    ))
    context = {
        "goal": "Test",
        "level": "Beginner",
        "hours_per_day": 2,
        "topics": [{"node_id": "topic-1", "title": "Foundations", "status": "not_started"}],
    }

    assert generate_weekly_plan(context, client=fake_client) == schedule


# ── 6. PDF & EMAIL TESTS ──────────────────────────────────────────────────────

def test_pdf_generation_shared_builder():
    pdf_bytes = generate_pdf_bytes(FRONTEND["beginner"], {"fe-b-0": "done"})
    assert pdf_bytes.startswith(b"%PDF")
    assert len(pdf_bytes) > 2000


def test_mailer_missing_credentials():
    import os
    os.environ["MAIL_EMAIL"] = ""
    os.environ["MAIL_PASSWORD"] = ""
    pdf_bytes = generate_pdf_bytes(FRONTEND["beginner"])
    result = send_roadmap_email("test@example.com", "Tester", FRONTEND["beginner"], pdf_bytes)
    assert result["success"] is False
    assert "SMTP credentials not configured" in result["error"]


# ── 7. REGISTER + PROTECTED PAGE REDIRECT TESTS ───────────────────────────────

def test_register_new_user(client):
    """Register a fresh user and confirm they land on a protected dashboard page."""
    import os
    with app.app_context():
        u = User.query.filter_by(email="newreg@test.com").first()
        if u:
            db.session.delete(u)
            db.session.commit()
    res = client.post("/signup", data={
        "username": "newreg_user",
        "email": "newreg@test.com",
        "password": "NewPass123!",
        "confirm_password": "NewPass123!",
    }, follow_redirects=True)
    assert res.status_code == 200
    assert b"Dashboard" in res.data or b"Generate" in res.data or b"Welcome" in res.data


def test_protected_pages_redirect_to_login(client):
    """Unauthenticated GET on dashboard/generate/history must 302 -> /login."""
    for path in ["/dashboard", "/generate", "/history"]:
        r = client.get(path)
        assert r.status_code == 302, f"{path} did not redirect"
        assert "/login" in r.headers.get("Location", ""), f"{path} redirected to unexpected loc"


def test_database_url_env_whitespace_is_stripped(monkeypatch):
    from app import _database_url_from_env

    monkeypatch.setenv("DATABASE_URL", " \t\r\npostgres://localhost/path \n ")

    assert _database_url_from_env() == "postgres://localhost/path"


def _sample_skill_quiz():
    return {
        "questions": [
            {
                "level": level,
                "question": f"Question {index + 1} about the career?",
                "choices": [f"Choice {choice} for question {index + 1}" for choice in range(4)],
                "answer_index": index % 4,
            }
            for index, level in enumerate(
                ["beginner", "beginner", "intermediate", "intermediate", "advanced", "advanced"]
            )
        ]
    }


def test_skill_quiz_parses_and_validates_four_choice_json(monkeypatch):
    from types import SimpleNamespace
    from skill_quiz import MAX_TOKENS, SkillQuizError, generate_quiz, parse_quiz_response, public_questions

    raw_quiz = _sample_skill_quiz()
    parsed = parse_quiz_response(f"```json\n{json.dumps(raw_quiz)}\n```")
    assert len(parsed) == 6
    assert [question["level"] for question in parsed] == [
        "beginner", "beginner", "intermediate", "intermediate", "advanced", "advanced"
    ]
    assert all(len(question["choices"]) == 4 for question in parsed)
    assert all("answer_index" not in question for question in public_questions(parsed))

    invalid = _sample_skill_quiz()
    invalid["questions"][0]["choices"].pop()
    with pytest.raises(SkillQuizError):
        parse_quiz_response(json.dumps(invalid))
    with pytest.raises(SkillQuizError):
        parse_quiz_response("```json\nnot valid JSON\n```")

    request_options = {}
    response = SimpleNamespace(choices=[SimpleNamespace(
        finish_reason="stop",
        message=SimpleNamespace(content=json.dumps(raw_quiz)),
    )])
    fake_client = SimpleNamespace(chat=SimpleNamespace(
        completions=SimpleNamespace(create=lambda **kwargs: (request_options.update(kwargs), response)[1])
    ))
    generated = generate_quiz("Python developer", client=fake_client)
    assert len(generated) == 6
    assert request_options["response_format"] == {"type": "json_object"}
    assert request_options["max_tokens"] >= MAX_TOKENS


def test_skill_quiz_level_suggestion_rules():
    from skill_quiz import score_quiz, validate_quiz

    questions = validate_quiz(_sample_skill_quiz())
    perfect = {question["id"]: question["answer_index"] for question in questions}
    scores, level = score_quiz(questions, {**perfect, "q1": (perfect["q1"] + 1) % 4})
    assert scores["beginner"] == 1
    assert level == "beginner"

    scores, level = score_quiz(questions, {**perfect, "q3": (perfect["q3"] + 1) % 4})
    assert scores["intermediate"] == 1
    assert level == "intermediate"

    scores, level = score_quiz(questions, perfect)
    assert scores == {"beginner": 2, "intermediate": 2, "advanced": 2}
    assert level == "advanced"

    advanced_zero = {**perfect, "q5": (perfect["q5"] + 1) % 4, "q6": (perfect["q6"] + 1) % 4}
    _, level = score_quiz(questions, advanced_zero)
    assert level == "intermediate"


def test_skill_quiz_attempt_hides_answers_and_scores_server_side(client, users, monkeypatch):
    import skill_quiz

    client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"})
    monkeypatch.setattr(skill_quiz, "generate_quiz", lambda goal: skill_quiz.validate_quiz(_sample_skill_quiz()))
    created = client.post("/api/skill-quiz", json={"goal": "Python developer"})
    assert created.status_code == 201
    data = created.get_json()
    assert len(data["questions"]) == 6
    assert "answer_index" not in json.dumps(data["questions"])

    with app.app_context():
        attempt = db.session.get(SkillQuizAttempt, data["attempt_id"])
        stored_questions = json.loads(attempt.questions_json)
        assert all("answer_index" in question for question in stored_questions)
        expected_answers = {question["id"]: question["answer_index"] for question in stored_questions}
        expected_answers["q6"] = (expected_answers["q6"] + 1) % 4

    submitted = client.post(
        f"/api/skill-quiz/{data['attempt_id']}/submit",
        json={"answers": expected_answers},
    )
    assert submitted.status_code == 200
    assert submitted.get_json()["scores"] == {"beginner": 2, "intermediate": 2, "advanced": 1}
    assert submitted.get_json()["suggested_level"] == "advanced"
    assert "answer_index" not in json.dumps(submitted.get_json())
    assert client.post(
        f"/api/skill-quiz/{data['attempt_id']}/submit",
        json={"answers": expected_answers},
    ).status_code == 409


def test_skill_quiz_generation_failure_keeps_manual_level_available(client, users, monkeypatch):
    import skill_quiz

    client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"})

    def fail_generation(goal):
        raise skill_quiz.SkillQuizError("Groq unavailable")

    monkeypatch.setattr(skill_quiz, "generate_quiz", fail_generation)
    response = client.post("/api/skill-quiz", json={"goal": "Python developer"})

    assert response.status_code == 503
    assert response.get_json()["manual_fallback"] is True
    page = client.get("/generate")
    assert page.status_code == 200
    assert b'name="level"' in page.data


# ── 8. GROQ_MODEL ENV VAR TEST ────────────────────────────────────────────────

def test_groq_model_env_var():
    """GROQ_MODEL in planner uses env var, not hardcoded string."""
    import importlib
    import os
    import planner as p
    # Default
    assert hasattr(p, "GROQ_MODEL"), "GROQ_MODEL constant missing from planner"
    # Can be overridden
    os.environ["GROQ_MODEL"] = "test-model"
    importlib.reload(p)
    assert p.GROQ_MODEL == "test-model"
    # Restore
    del os.environ["GROQ_MODEL"]
    importlib.reload(p)


# ── 9. SKIPPED NODES EXCLUDED FROM PROGRESS % ─────────────────────────────────

def test_skipped_nodes_excluded_from_pct(client, alice_roadmap):
    """Skipping a node must shrink the denominator in the progress API."""
    client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"})

    # Mark fe-b-0 done, fe-b-1 skipped
    client.post(f"/api/roadmap/{alice_roadmap}/progress", json={"node_id": "fe-b-0", "status": "done"})
    res = client.post(f"/api/roadmap/{alice_roadmap}/progress", json={"node_id": "fe-b-1", "status": "skipped"})
    data = res.get_json()

    # 'total' in the response must exclude skipped
    assert data["success"] is True
    # pct must be > 0 (at least fe-b-0 is done) and < 100
    assert data["pct"] > 0
    # total must not count fe-b-1
    with app.app_context():
        from models import RoadmapHistory
        import json as _json
        rm = db.session.get(RoadmapHistory, alice_roadmap)
        rd = _json.loads(rm.roadmap_json)
        all_ids = [n["id"] for n in rd.get("nodes", [])] + \
                  [s["id"] for n in rd.get("nodes", []) for s in n.get("subs", [])]
    assert data["total"] == len(all_ids) - 1  # skipped fe-b-1 not counted


# ── 10. MODEL FALLBACK TEST ───────────────────────────────────────────────────

def test_planner_model_fallback_on_404(monkeypatch):
    """When primary model returns 404, planner falls back to the next candidate model."""
    import planner as p
    from unittest.mock import MagicMock

    call_models = []
    call_messages = []

    def mock_create(*args, **kwargs):
        model = kwargs.get("model")
        call_models.append(model)
        call_messages.append(kwargs.get("messages", []))
        if model == p.FALLBACK_MODELS[0]:
            # Simulate decommissioned / 404 model
            raise Exception("Error code: 404 - model_not_found: model does not exist")
        # Fallback model succeeds
        mock_resp = MagicMock()
        mock_resp.choices = [
            MagicMock(message=MagicMock(content="""{
                "career": "Robotics", "level": "Beginner", "duration": "3 months", "hours_per_day": 2, "source": "ai",
                "nodes": [{"id": "r-1", "t": "Basics", "time": "1 week", "d": "Intro", "res": [], "subs": []}]
            }"""))
        ]
        return mock_resp

    mock_client = MagicMock()
    mock_client.chat.completions.create = mock_create

    # Monkeypatch Groq client creation
    monkeypatch.setattr("groq.Groq", lambda api_key: mock_client)
    monkeypatch.setenv("GROQ_API_KEY", "gsk_dummy_test_key_1234567890")

    result = p._generate_with_groq("Robotics", "Beginner")
    assert result["career"] == "Robotics"
    assert len(call_models) >= 2
    assert call_models[0] == p.FALLBACK_MODELS[0]
    assert call_models[1] == p.FALLBACK_MODELS[1]
    prompts = "\n".join(message["content"] for message in call_messages[1])
    assert "2 hours of study per day" in prompts
    assert "Duration: 3 months" not in prompts
    assert "duration" not in result


# ── 11. MULTI-VIEW SWITCHER TESTS ─────────────────────────────────────────────

def test_multiview_template_rendering(client, alice_roadmap):
    """Roadmap page renders the 4-view switcher tabs and view panels with only default visible."""
    import re
    client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"})
    res = client.get(f"/roadmap/{alice_roadmap}")
    assert res.status_code == 200

    # Verify tab buttons exist with accessibility roles and attributes
    assert b'id="tab-journey"' in res.data
    assert b'id="tab-map"' in res.data
    assert b'id="tab-board"' in res.data
    assert b'id="tab-timeline"' in res.data
    assert b'id="roadmap-finish-chip"' in res.data
    assert b'role="tablist"' in res.data
    assert b'aria-selected="true"' in res.data
    assert b'aria-controls="view-journey"' in res.data

    # Verify CSS rule [hidden]{display:none!important}
    assert b'[hidden]' in res.data
    assert b'display: none !important' in res.data

    # Verify exactly one panel per view exists
    panels = re.findall(rb'id="view-(journey|map|board|timeline)"', res.data)
    assert len(panels) == 4
    assert set(panels) == {b'journey', b'map', b'board', b'timeline'}

    # Verify only the default view (Journey) is not hidden, while the other 3 are hidden
    html = res.data.decode('utf-8')
    assert re.search(r'<div\s+id="view-journey"[^>]*>', html) is not None
    assert 'id="view-journey" class="roadmap-view-panel" role="tabpanel" aria-labelledby="tab-journey" tabindex="0">' in html
    assert 'hidden' not in html[html.find('id="view-journey"'):html.find('id="view-journey"') + 120]

    for v in ['map', 'board', 'timeline']:
        idx = html.find(f'id="view-{v}"')
        assert idx != -1
        snippet = html[idx:idx + 120]
        assert 'hidden' in snippet, f"view-{v} was expected to have hidden attribute"


def test_multiview_progress_lifecycle(client, alice_roadmap):
    """Progress updates integrate with the multi-view status model."""
    client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"})

    # Set in_progress
    r1 = client.post(f"/api/roadmap/{alice_roadmap}/progress", json={"node_id": "fe-b-0", "status": "in_progress"})
    assert r1.status_code == 200
    assert r1.get_json()["status"] == "in_progress"

    # Set done
    r2 = client.post(f"/api/roadmap/{alice_roadmap}/progress", json={"node_id": "fe-b-0", "status": "done"})
    assert r2.status_code == 200
    assert r2.get_json()["status"] == "done"
    assert r2.get_json()["pct"] > 0


def test_multiview_zero_and_full_progress(client, users):
    """Test roadmap with 0% progress and 100% progress."""
    import json
    with app.app_context():
        # Create zero progress roadmap
        rm_zero = RoadmapHistory(
            user_id=users["alice_id"],
            goal="Zero Progress Test",
            level="Beginner",
            duration="1 month",
            hours_per_day=2,
            source="curated",
            roadmap_json=json.dumps({
                "career": "Zero Progress Test", "level": "Beginner", "duration": "1 month",
                "hours_per_day": 2, "source": "curated",
                "nodes": [{"id": "z-1", "t": "Topic", "time": "1 week", "d": "", "res": [], "subs": []}]
            }),
            status="active"
        )
        db.session.add(rm_zero)
        db.session.commit()
        zero_id = rm_zero.id

    client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"})
    r_zero = client.get(f"/roadmap/{zero_id}")
    assert r_zero.status_code == 200
    assert b"0% complete" in r_zero.data

    # Mark to 100%
    r_done = client.post(f"/api/roadmap/{zero_id}/progress", json={"node_id": "z-1", "status": "done"})
    assert r_done.status_code == 200
    assert r_done.get_json()["pct"] == 100


# ── PHASE 6: PROJECT SUGGESTIONS TESTS ───────────────────────────────────────

from project_generator import (
    get_fallback_projects,
    validate_and_repair_projects,
)
from models import ProjectSuggestion, UserProject


# 6a. Project validator — valid schema passes through unchanged
def test_project_validator_valid_schema():
    raw = {
        "projects": [
            {
                "level": "beginner",
                "title": "Build a CLI Todo App",
                "goal": "Practice Python fundamentals.",
                "skills": ["Python", "argparse"],
                "steps": ["Set up project", "Implement add/list/remove"],
                "deliverable": "Working CLI tool on GitHub",
                "est_time": "2-3 hours",
                "resources": [["Python Docs", "https://docs.python.org"]],
            }
        ]
    }
    result = validate_and_repair_projects(raw, "Python Developer", "Beginner", "CLI Apps")
    assert result["projects"][0]["title"] == "Build a CLI Todo App"
    assert result["projects"][0]["resources"][0][1].startswith("https://")


# 6b. Project validator — strips http:// resources, keeps https://
def test_project_validator_strips_insecure_urls():
    raw = {
        "projects": [
            {
                "level": "intermediate",
                "title": "REST API",
                "goal": "Build an API",
                "skills": ["FastAPI"],
                "steps": ["Design routes"],
                "deliverable": "API repo",
                "est_time": "weekend",
                "resources": [
                    ["Good", "https://fastapi.tiangolo.com"],
                    ["Bad", "http://evil.com/xss"],
                ],
            }
        ]
    }
    result = validate_and_repair_projects(raw, "Python Developer", "Intermediate", "APIs")
    proj = result["projects"][0]
    urls = [r[1] for r in proj["resources"]]
    assert all(u.startswith("https://") for u in urls)
    assert len(urls) == 1


# 6c. Project validator — empty input gives fallback
def test_project_validator_empty_input():
    result = validate_and_repair_projects({}, "Data Science", "Beginner", "NumPy")
    assert len(result["projects"]) == 3  # fallback always returns 3


# 6d. Fallback generator returns exactly 3 projects with required fields
def test_fallback_generator_structure():
    result = get_fallback_projects("Machine Learning", "AI Engineer", "Intermediate", is_capstone=False)
    projs = result["projects"]
    assert len(projs) == 3
    for p in projs:
        for field in ("level", "title", "goal", "skills", "steps", "deliverable", "est_time"):
            assert field in p, f"Missing field '{field}' in project: {p}"
        assert p["level"] in ("beginner", "intermediate", "challenge")
        for res in p.get("resources", []):
            assert res[1].startswith("https://"), f"Insecure URL in fallback: {res[1]}"


# 6e. Fallback capstone returns correctly shaped capstone projects
def test_fallback_generator_capstone():
    result = get_fallback_projects("Cloud Architecture", "DevOps Engineer", "Advanced", is_capstone=True)
    projs = result["projects"]
    assert len(projs) == 3
    # At least 2 of 3 capstone fallback titles reference capstone/portfolio/integration
    keywords = ("Capstone", "Portfolio", "Integration", "Full-Stack", "Foundation")
    matched = sum(1 for p in projs if any(k in p["title"] for k in keywords))
    assert matched >= 2, f"Expected capstone-flavored titles, got: {[p['title'] for p in projs]}"


# 6f. Project API IDOR — user B cannot access user A's projects
def test_project_api_idor(client, users, alice_roadmap):
    # Login as Bob
    client.post("/login", data={"email": "bob@test.com", "password": "Secret123!"})
    # Try to access Alice's roadmap projects
    r = client.get(f"/api/roadmap/{alice_roadmap}/projects/fe-b-0")
    assert r.status_code == 404
    data = r.get_json()
    assert not data["success"]


# 6g. Project API GET — returns projects for owned roadmap node
def test_project_api_get_owned(client, users, alice_roadmap):
    client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"})
    r = client.get(f"/api/roadmap/{alice_roadmap}/projects/fe-b-0")
    assert r.status_code == 200
    data = r.get_json()
    assert data["success"]
    assert "projects" in data
    assert isinstance(data["projects"], list)
    assert len(data["projects"]) == 3


# 6h. Project API POST — valid status update
def test_project_api_post_status(client, users, alice_roadmap):
    client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"})
    r = client.post(
        f"/api/roadmap/{alice_roadmap}/projects/fe-b-0",
        json={"project_index": 0, "status": "started"}
    )
    assert r.status_code == 200
    data = r.get_json()
    assert data["success"]
    assert data["status"] == "started"
    assert data["project_index"] == 0


# 6i. Project API POST — invalid project_index rejected
def test_project_api_post_invalid_index(client, users, alice_roadmap):
    client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"})
    r = client.post(
        f"/api/roadmap/{alice_roadmap}/projects/fe-b-0",
        json={"project_index": 99, "status": "started"}
    )
    assert r.status_code == 400
    assert not r.get_json()["success"]


# 6j. Project API POST — invalid status rejected
def test_project_api_post_invalid_status(client, users, alice_roadmap):
    client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"})
    r = client.post(
        f"/api/roadmap/{alice_roadmap}/projects/fe-b-0",
        json={"project_index": 0, "status": "in_space"}
    )
    assert r.status_code == 400
    assert not r.get_json()["success"]


# 6k. Project API POST — valid GitHub URL accepted
def test_project_api_post_github_url_valid(client, users, alice_roadmap):
    client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"})
    r = client.post(
        f"/api/roadmap/{alice_roadmap}/projects/fe-b-0",
        json={"project_index": 1, "github_url": "https://github.com/alice/my-project"}
    )
    assert r.status_code == 200
    data = r.get_json()
    assert data["success"]
    assert data["github_url"] == "https://github.com/alice/my-project"


# 6l. Project API POST — invalid GitHub URL rejected
def test_project_api_post_github_url_invalid(client, users, alice_roadmap):
    client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"})
    r = client.post(
        f"/api/roadmap/{alice_roadmap}/projects/fe-b-0",
        json={"project_index": 1, "github_url": "https://evil.com/phish"}
    )
    assert r.status_code == 400
    assert not r.get_json()["success"]


# 6m. User projects portfolio endpoint — returns saved projects
def test_user_projects_portfolio(client, users, alice_roadmap):
    client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"})
    # Save a project first
    client.post(
        f"/api/roadmap/{alice_roadmap}/projects/fe-b-0",
        json={"project_index": 2, "status": "done"}
    )
    r = client.get(f"/api/roadmap/{alice_roadmap}/user-projects")
    assert r.status_code == 200
    data = r.get_json()
    assert data["success"]
    assert any(p["node_id"] == "fe-b-0" for p in data["projects"])


# 6n. PDF generation still works (projects section is optional, never breaks PDF)
def test_pdf_includes_projects_section(client, users, alice_roadmap):
    """PDF must render without error even when no UserProject rows exist."""
    from ai_generator import generate_pdf_bytes
    with app.app_context():
        rm = RoadmapHistory.query.get(alice_roadmap)
        roadmap_data = json.loads(rm.roadmap_json)
        from converters import skills_to_nodes
        if "nodes" not in roadmap_data:
            roadmap_data = skills_to_nodes(roadmap_data)
        roadmap_data["_roadmap_id"] = alice_roadmap
        roadmap_data["_user_id"] = users["alice_id"]
        pdf_bytes = generate_pdf_bytes(roadmap_data, {})
    assert isinstance(pdf_bytes, bytes)
    assert len(pdf_bytes) > 1000
    assert pdf_bytes[:4] == b"%PDF"
