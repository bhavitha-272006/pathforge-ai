# planner.py
# ─────────────────────────────────────────────────────────────
#  Decision flow:
#
#  User enters goal
#       │
#       ▼
#  Match curated roadmaps?  ──YES──▶  Return (converted to nodes format)
#       │
#      NO
#       │
#       ▼
#  Found in AI cache DB?   ──YES──▶  Return from DB (no API call)
#       │                              + increment hit_count
#      NO
#       │
#       ▼
#  Call Groq AI API (openai/gpt-oss-20b)
#       │
#       ▼
#  Validate & repair JSON schema
#       │
#       ▼
#  Save to cache DB forever
#       │
#       ▼
#  Return to user
# ─────────────────────────────────────────────────────────────

import json
import os
import re
import time
from datetime import datetime

from dotenv import load_dotenv
from roadmaps import ROADMAP_REGISTRY
from converters import skills_to_nodes, validate_and_repair_ai_roadmap

load_dotenv()

# Model configuration: default is openai/gpt-oss-20b (official Groq replacement)
DEFAULT_MODEL = "openai/gpt-oss-20b"
FALLBACK_MODELS = [
    "openai/gpt-oss-20b",
    "qwen/qwen3.8-27b",
    "openai/gpt-oss-120b",
]
GROQ_MODEL = os.environ.get("GROQ_MODEL", DEFAULT_MODEL)


# ─────────────────────────────────────────────
#  HELPERS
# ─────────────────────────────────────────────
def _normalize(text: str) -> str:
    """Lowercase + collapse whitespace."""
    return " ".join(text.lower().split())


def _make_cache_key(goal: str, level: str) -> str:
    """Unique key per career+level combination."""
    return f"{_normalize(goal)}|{_normalize(level)}"


# ─────────────────────────────────────────────
#  MANUAL MATCHER (stricter than before)
# ─────────────────────────────────────────────
def _find_manual_key(goal: str):
    """
    Look up a curated roadmap key for the given goal.

    Priority:
      1. Exact match (after normalisation)
      2. Registry key is a known alias that fully equals the normalised goal
      3. Registry key starts with the normalised goal (prefix, min 5 chars)
      4. Normalised goal starts with the registry key (min 5 chars)

    Short substrings (< 5 chars) are ignored to prevent false positives such as
    "ios" matching "devios" or "ai" matching "artisan".
    """
    norm = _normalize(goal)

    # Pass 1 — exact
    if norm in ROADMAP_REGISTRY:
        return norm

    # Pass 2 — prefix / suffix containment (require ≥ 5 chars)
    MIN_LEN = 5
    best = None
    for key in ROADMAP_REGISTRY:
        if len(key) < MIN_LEN and len(norm) < MIN_LEN:
            continue
        if key == norm:
            return key
        if len(key) >= MIN_LEN and norm.startswith(key):
            if best is None or len(key) > len(best):
                best = key
        if len(norm) >= MIN_LEN and key.startswith(norm):
            if best is None or len(key) > len(best):
                best = key

    if best:
        return best

    # Pass 3 — strict word-boundary containment (goal words all inside key or vice-versa)
    norm_words = set(norm.split())
    for key in ROADMAP_REGISTRY:
        key_words = set(key.split())
        if len(norm_words) >= 1 and norm_words <= key_words:
            if best is None or len(key) > len(best):
                best = key
        if len(key_words) >= 1 and key_words <= norm_words:
            if best is None or len(key) > len(best):
                best = key

    return best


def _load_manual(key: str, level: str, duration: int, hours: int) -> dict:
    """Load a curated roadmap and convert to new nodes format."""
    level_key = _normalize(level)
    if level_key not in ("beginner", "intermediate", "advanced"):
        level_key = "beginner"
    roadmap = dict(ROADMAP_REGISTRY[key][level_key])
    roadmap["duration"]      = f"{duration} months"
    roadmap["hours_per_day"] = hours
    roadmap["source"]        = "curated"
    # Convert to new format
    return skills_to_nodes(roadmap)


# ─────────────────────────────────────────────
#  CACHE — read & write  (uses Flask app context)
# ─────────────────────────────────────────────
def _get_from_cache(goal: str, level: str, duration: int, hours: int):
    """
    Look up the DB cache. Returns a roadmap dict (nodes format) if found, else None.
    Also updates hit_count and last_used_at.
    """
    try:
        from models import db, CachedRoadmap
        key = _make_cache_key(goal, level)
        cached = CachedRoadmap.query.filter_by(cache_key=key).first()
        if cached:
            roadmap = json.loads(cached.roadmap_json)
            # Patch with user's chosen duration & hours
            roadmap["duration"]      = f"{duration} months"
            roadmap["hours_per_day"] = hours
            roadmap["source"]        = "ai_cached"
            # Update stats
            cached.hit_count   += 1
            cached.last_used_at = datetime.utcnow()
            db.session.commit()
            print(f"[Cache HIT] '{goal}' level='{level}' (used {cached.hit_count} times)")
            return roadmap
    except Exception as e:
        print(f"[Cache read error]: {e}")
    return None


def _save_to_cache(goal: str, level: str, roadmap: dict):
    """
    Save a validated AI-generated roadmap to the DB cache.
    Silently skips if already exists (race condition safety).
    """
    try:
        from models import db, CachedRoadmap
        key = _make_cache_key(goal, level)
        exists = CachedRoadmap.query.filter_by(cache_key=key).first()
        if exists:
            return
        entry = CachedRoadmap(
            cache_key    = key,
            goal         = roadmap.get("career", goal),
            level        = level,
            roadmap_json = json.dumps(roadmap),
            hit_count    = 1,
        )
        db.session.add(entry)
        db.session.commit()
        print(f"[Cache SAVED] '{goal}' level='{level}' stored in DB")
    except Exception as e:
        print(f"[Cache save error]: {e}")


# ─────────────────────────────────────────────
#  JSON CLEANER
# ─────────────────────────────────────────────
def _clean_json(raw: str) -> str:
    """Strip markdown code fences and extract the outermost JSON object."""
    raw = raw.strip()
    raw = re.sub(r"^```(?:json)?\s*", "", raw)
    raw = re.sub(r"\s*```$", "", raw)
    raw = raw.strip()
    match = re.search(r"\{.*\}", raw, re.DOTALL)
    if match:
        return match.group(0)
    return raw


# ─────────────────────────────────────────────
#  AI SYSTEM PROMPT (new nodes format)
# ─────────────────────────────────────────────
_SYSTEM_PROMPT = """
You are a career roadmap generator. Return ONLY a valid JSON object — no explanation,
no markdown, no text before or after.

The JSON structure must be EXACTLY:
{
  "career": "Career Goal Name",
  "level": "Beginner",
  "duration": "3 months",
  "hours_per_day": 2,
  "source": "ai",
  "nodes": [
    {
      "id": "unique-short-id",
      "t": "Main Topic Name",
      "time": "2 weeks",
      "d": "Brief description + hands-on tasks for this topic.",
      "res": [["Resource Title", "https://example.com"]],
      "subs": [
        {
          "id": "unique-short-id-1",
          "t": "Sub-topic name",
          "time": "3 days",
          "d": "What to learn here.",
          "res": [["Title", "https://example.com"]]
        }
      ]
    }
  ]
}

Rules:
- Include 6 to 8 main topics (nodes).
- Each main topic: 2 to 4 sub-topics.
- All IDs must be unique short strings (e.g. "py", "py1", "py-oop").
- Resources: ONLY real, free, publicly accessible URLs starting with https://.
  Prefer official docs, Kaggle Learn, Khan Academy, freeCodeCamp, YouTube.
- Keep total node count (mains + subs) under 40.
- Output ONLY the JSON object. Nothing else.
""".strip()


# ─────────────────────────────────────────────
#  GROQ AI GENERATOR
# ─────────────────────────────────────────────
def _generate_with_groq(goal: str, level: str, duration: int, hours: int) -> dict:
    """Call Groq API, validate and repair the result. Retries once on bad JSON."""
    api_key = os.environ.get("GROQ_API_KEY", "").strip()
    if not api_key:
        raise ValueError("GROQ_API_KEY missing in .env file.")

    try:
        from groq import Groq
    except ImportError:
        raise ImportError("Run: pip install groq")

    client = Groq(api_key=api_key)

    user_msg = (
        f"Generate a career roadmap for:\n"
        f"Career Goal: {goal}\n"
        f"Level: {level}\n"
        f"Duration: {duration} months\n"
        f"Daily Study Hours: {hours} hours per day\n\n"
        f"Return ONLY the JSON object. No other text."
    )

    # Build model trial list: primary model first, followed by remaining fallbacks
    models_to_try = [GROQ_MODEL] + [m for m in FALLBACK_MODELS if m != GROQ_MODEL]

    last_error = None
    for model_idx, model_name in enumerate(models_to_try):
        for attempt in range(2):
            try:
                response = client.chat.completions.create(
                    model=model_name,
                    messages=[
                        {"role": "system", "content": _SYSTEM_PROMPT},
                        {"role": "user",   "content": user_msg},
                    ],
                    temperature=0.3,
                    max_tokens=4000,
                    reasoning_effort="low",
                    response_format={"type": "json_object"},
                    timeout=45,          # stay within gunicorn --timeout 60
                )
                raw = response.choices[0].message.content
                print(f"[Groq] model={model_name} attempt={attempt+1} for '{goal}' ({level})")

                if not raw or not raw.strip():
                    raise ValueError("Groq returned an empty response.")

                cleaned = _clean_json(raw)
                parsed  = json.loads(cleaned)
                validated = validate_and_repair_ai_roadmap(
                    parsed, goal, level, f"{duration} months", hours
                )
                return validated

            except json.JSONDecodeError as e:
                last_error = f"Invalid JSON ({e})"
                if attempt == 0:
                    print(f"[Groq] model={model_name} JSON parse failed on attempt 1, retrying: {e}")
                    time.sleep(1)
                    continue
                print(f"[Groq] model={model_name} JSON parse failed on attempt 2.")
                break  # try next fallback model

            except Exception as e:
                err_str = str(e)
                last_error = err_str
                # Check if model is not found / decommissioned / 404
                if any(k in err_str.lower() for k in ["not found", "404", "decommissioned", "not exist", "access"]):
                    next_model = models_to_try[model_idx + 1] if model_idx + 1 < len(models_to_try) else "None"
                    print(f"[Groq Warning] Model '{model_name}' unavailable ({err_str[:60]}). Falling back to '{next_model}'...")
                    break  # immediately try next fallback model
                if attempt == 0:
                    print(f"[Groq] model={model_name} error on attempt 1, retrying: {e}")
                    time.sleep(1)
                    continue
                print(f"[Groq] model={model_name} failed on attempt 2: {e}")
                break

    raise ValueError(f"AI generation failed across available models: {last_error}")


# ─────────────────────────────────────────────
#  PUBLIC API — called from app.py
# ─────────────────────────────────────────────
def get_roadmap(goal: str, level: str, duration: int, hours: int) -> dict:
    """
    Priority order:
      1. Curated manual roadmaps  (instant, offline, nodes format)
      2. DB cache                 (instant, no API call)
      3. Groq AI generation       (API call, validated, then cached)

    Always returns the new nodes[] format.
    On error returns {"source": "ai_error", "error": "...", ...}
    """

    # ── 1. Manual match ──
    key = _find_manual_key(goal)
    if key:
        print(f"[Planner] CURATED match: '{key}' for '{goal}'")
        return _load_manual(key, level, duration, hours)

    # ── 2. Cache hit ──
    cached = _get_from_cache(goal, level, duration, hours)
    if cached:
        return cached

    # ── 3. Groq AI call ──
    print(f"[Planner] CACHE MISS → calling Groq AI for '{goal}' ({level})")
    try:
        roadmap = _generate_with_groq(goal, level, duration, hours)
        _save_to_cache(goal, level, roadmap)
        return roadmap
    except Exception as e:
        print(f"[Planner ERROR]: {e}")
        return {
            "career":        goal,
            "goal":          goal,
            "level":         level,
            "duration":      f"{duration} months",
            "hours_per_day": hours,
            "source":        "ai_error",
            "error":         str(e),
            "nodes":         [],
        }


# ─────────────────────────────────────────────
#  ADMIN HELPERS
# ─────────────────────────────────────────────
def list_cached_roadmaps():
    """Print all cached AI roadmaps. Run in Flask shell."""
    from models import CachedRoadmap
    all_cached = CachedRoadmap.query.order_by(CachedRoadmap.hit_count.desc()).all()
    print(f"\n{'GOAL':<30} {'LEVEL':<15} {'HITS':<8} CACHED ON")
    print("-" * 70)
    for c in all_cached:
        print(f"{c.goal:<30} {c.level:<15} {c.hit_count:<8} {c.created_at.strftime('%d %b %Y')}")
    print(f"\nTotal cached: {len(all_cached)}")
