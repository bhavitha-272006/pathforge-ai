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
from models import User, RoadmapHistory, NodeProgress, CachedRoadmap
from converters import validate_and_repair_ai_roadmap, skills_to_nodes
from planner import _find_manual_key, get_roadmap
from roadmaps import FRONTEND
from ai_generator import generate_pdf_bytes, generate_pdf
from mailer import send_roadmap_email, _build_html_body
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
        "duration": "3 months",
        "hours_per_day": 2,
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
    rm = get_roadmap("Backend Developer", "intermediate", 4, 3)
    assert rm["source"] == "curated"
    assert len(rm["nodes"]) > 0
    assert "career" in rm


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
    res = client.get("/logout", follow_redirects=True)
    assert res.status_code == 200
    assert b"logged out" in res.data


def test_open_redirect_protection(client):
    client.post("/login", data={"email": "alice@test.com", "password": "Secret123!"})
    # Attempt redirect to external site
    res = client.get("/login?next=https://malicious.com")
    assert "https://malicious.com" not in res.headers.get("Location", "")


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
    res = client.get(f"/send_email/{alice_roadmap}")
    assert res.status_code == 404

    # Bob tries to access Alice's API roadmap
    res = client.get(f"/api/roadmap/{alice_roadmap}")
    assert res.status_code == 404

    # Bob tries to update Alice's progress
    res = client.post(f"/api/roadmap/{alice_roadmap}/progress", json={"node_id": "fe-b-0", "status": "done"})
    assert res.status_code == 404

    # Bob tries to delete Alice's roadmap
    res = client.post(f"/delete_roadmap/{alice_roadmap}")
    assert res.status_code == 404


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

    def mock_create(*args, **kwargs):
        model = kwargs.get("model")
        call_models.append(model)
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

    result = p._generate_with_groq("Robotics", "Beginner", 3, 2)
    assert result["career"] == "Robotics"
    assert len(call_models) >= 2
    assert call_models[0] == p.FALLBACK_MODELS[0]
    assert call_models[1] == p.FALLBACK_MODELS[1]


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
