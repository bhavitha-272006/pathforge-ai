"""
converters.py
Bidirectional conversion between the legacy skills[] format and the new nodes[] format.

Old format (stored in roadmap_history for pre-upgrade roadmaps):
  {goal, level, duration, hours_per_day, source, skills:[{name,duration,topics,tasks,resources}]}

New format (produced by planner.py for all new roadmaps):
  {career, level, duration, hours_per_day, source, nodes:[
      {id, t, time, d, res:[[title,url],...], subs:[{id,t,time,d,res}]}
  ]}

Node IDs are built as:
  main: "{prefix}-{i}"          e.g. "fe-b-0"
  sub : "{prefix}-{i}-{j}"     e.g. "fe-b-0-2"
where prefix = "{career_abbr}-{level_abbr}" and level_abbr is the first letter.

IDs are STABLE as long as the data order does not change.
"""

import re

# ── Canonical abbreviations for curated careers ──────────────────────────────
_CAREER_ABBR = {
    "frontend developer":          "fe",
    "backend developer":           "be",
    "full stack developer":        "fs",
    "ai / ml engineer":            "ai",
    "data scientist":              "ds",
    "cyber security engineer":     "cy",
    "devops engineer":             "do",
    "mobile developer":            "mob",
    "blockchain developer":        "bc",
    "game developer":              "ga",
    "data analyst":                "da",
    "cloud engineer":              "ce",
    "ar/vr developer":             "ar",
    "ui/ux designer":              "ux",
    "embedded systems engineer":   "em",
    "qa/testing engineer":         "qa",
}


def _slug(text: str) -> str:
    """Short URL-safe slug, max 8 chars, for AI-generated career names."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:8]


def _career_abbr(goal: str) -> str:
    return _CAREER_ABBR.get(goal.strip().lower(), _slug(goal))


def _level_abbr(level: str) -> str:
    return (level or "b")[0].lower()


def _node_prefix(goal: str, level: str) -> str:
    return f"{_career_abbr(goal)}-{_level_abbr(level)}"


# ── Old → New ────────────────────────────────────────────────────────────────

def skills_to_nodes(roadmap: dict) -> dict:
    """
    Convert a legacy skills[] roadmap to the new nodes[] format.
    If the roadmap already has 'nodes', return it unchanged.
    """
    if "nodes" in roadmap:
        return roadmap  # already new format

    goal  = roadmap.get("goal", roadmap.get("career", ""))
    level = roadmap.get("level", "beginner")
    prefix = _node_prefix(goal, level)

    nodes = []
    for i, skill in enumerate(roadmap.get("skills", [])):
        main_id = f"{prefix}-{i}"

        # tasks → description prose
        tasks = skill.get("tasks", [])
        d = " · ".join(tasks) if tasks else ""

        # resources: [{title, url}] → [[title, url]]
        res = [
            [r.get("title", ""), r.get("url", "")]
            for r in skill.get("resources", [])
            if r.get("url", "").startswith("https://")
        ]

        # topics → sub-topics (no deeper nesting)
        subs = [
            {
                "id":   f"{main_id}-{j}",
                "t":    topic,
                "time": "",
                "d":    "",
                "res":  [],
            }
            for j, topic in enumerate(skill.get("topics", []))
        ]

        nodes.append({
            "id":   main_id,
            "t":    skill.get("name", ""),
            "time": skill.get("duration", ""),
            "d":    d,
            "res":  res,
            "subs": subs,
        })

    # Map old source values
    src_map = {"manual": "curated", "ai": "ai", "ai_cached": "ai_cached"}
    src = src_map.get(roadmap.get("source", "curated"), roadmap.get("source", "curated"))

    return {
        "career":        goal,
        "level":         level,
        "duration":      roadmap.get("duration", ""),
        "hours_per_day": roadmap.get("hours_per_day", 2),
        "source":        src,
        "nodes":         nodes,
        # keep legacy keys so old code paths (PDF, email) still work
        "goal":          goal,
    }


# ── New → Old (for PDF / email shared builder) ───────────────────────────────

def nodes_to_skills(roadmap: dict) -> dict:
    """
    Convert new nodes[] format to legacy skills[] for PDF / email rendering.
    If the roadmap already has 'skills', return it unchanged.
    """
    if "skills" in roadmap and "nodes" not in roadmap:
        return roadmap  # pure old format

    if "skills" in roadmap:
        # has both — old path still works
        return roadmap

    skills = []
    for node in roadmap.get("nodes", []):
        resources = [
            {"title": r[0], "url": r[1]}
            for r in node.get("res", [])
            if isinstance(r, (list, tuple)) and len(r) == 2
        ]
        topics = [s.get("t", "") for s in node.get("subs", [])]
        d = node.get("d", "")
        tasks = [t.strip() for t in re.split(r"[·;]", d) if t.strip()] if d else []

        skills.append({
            "name":      node.get("t", ""),
            "duration":  node.get("time", ""),
            "topics":    topics,
            "tasks":     tasks,
            "resources": resources,
        })

    src_map = {"curated": "manual", "ai": "ai", "ai_cached": "ai_cached"}
    src = src_map.get(roadmap.get("source", "manual"), roadmap.get("source", "manual"))

    return {
        "goal":          roadmap.get("career", roadmap.get("goal", "")),
        "level":         roadmap.get("level", ""),
        "duration":      roadmap.get("duration", ""),
        "hours_per_day": roadmap.get("hours_per_day", 2),
        "source":        src,
        "skills":        skills,
    }


# ── Progress migration ────────────────────────────────────────────────────────

def old_progress_to_node_statuses(progress_map: dict, roadmap: dict) -> dict:
    """
    Map old {skill_name: bool} progress to {node_id: status} for the new UI.
    Uses the nodes from the (possibly converted) roadmap.

    Args:
        progress_map: {skill_name: True/False} from old Progress table
        roadmap     : new-format roadmap dict (must have 'nodes')

    Returns:
        {node_id: "done"|"not_started"}
    """
    result = {}
    for node in roadmap.get("nodes", []):
        skill_name = node.get("t", "")
        done = progress_map.get(skill_name, False)
        result[node["id"]] = "done" if done else "not_started"
        for sub in node.get("subs", []):
            result[sub["id"]] = "not_started"
    return result


# ── Schema validator for AI output ───────────────────────────────────────────

def validate_and_repair_ai_roadmap(raw: dict, goal: str, level: str,
                                    duration: str, hours: int) -> dict:
    """
    Validate and repair an AI-generated roadmap dict.
    Returns a valid roadmap or raises ValueError with a friendly message.
    """
    if not isinstance(raw, dict):
        raise ValueError("AI response is not a JSON object.")

    nodes = raw.get("nodes", [])
    if not isinstance(nodes, list) or len(nodes) == 0:
        raise ValueError("AI response has no 'nodes' array.")

    # Cap at ~40 nodes total
    def node_count(node):
        if not isinstance(node, dict):
            return 0
        subs = node.get("subs", [])
        return 1 + (len(subs) if isinstance(subs, list) else 0)

    total = sum(node_count(node) for node in nodes)
    while total > 40 and nodes:
        nodes.pop()
        total = sum(node_count(node) for node in nodes)

    # Enforce 6-8 main topics
    nodes = nodes[:8]

    seen_ids: set = set()
    prefix = _node_prefix(goal, level)

    cleaned_nodes = []
    for i, node in enumerate(nodes):
        if not isinstance(node, dict):
            continue

        # Stable ID fallback
        nid = str(node.get("id", f"{prefix}-{i}")).strip() or f"{prefix}-{i}"
        if nid in seen_ids:
            nid = f"{prefix}-{i}"
        seen_ids.add(nid)

        res = []
        for r in node.get("res", []):
            if isinstance(r, (list, tuple)) and len(r) == 2:
                url = str(r[1])
                if url.startswith("https://"):
                    res.append([str(r[0]), url])
            elif isinstance(r, dict):
                url = r.get("url", "")
                if url.startswith("https://"):
                    res.append([r.get("title", ""), url])

        subs_raw = node.get("subs", [])
        if not isinstance(subs_raw, list):
            subs_raw = []
        # Enforce 2-4 sub-topics
        subs_raw = subs_raw[:4]

        cleaned_subs = []
        for j, sub in enumerate(subs_raw):
            if not isinstance(sub, dict):
                continue
            sid = str(sub.get("id", f"{nid}-{j}")).strip() or f"{nid}-{j}"
            if sid in seen_ids:
                sid = f"{nid}-{j}"
            seen_ids.add(sid)

            sub_res = []
            for r in sub.get("res", []):
                if isinstance(r, (list, tuple)) and len(r) == 2:
                    url = str(r[1])
                    if url.startswith("https://"):
                        sub_res.append([str(r[0]), url])
                elif isinstance(r, dict):
                    url = r.get("url", "")
                    if url.startswith("https://"):
                        sub_res.append([r.get("title", ""), url])

            cleaned_subs.append({
                "id":   sid,
                "t":    str(sub.get("t", sub.get("name", f"Topic {j+1}"))).strip(),
                "time": str(sub.get("time", sub.get("duration", ""))).strip(),
                "d":    str(sub.get("d", sub.get("description", ""))).strip(),
                "res":  sub_res,
            })

        cleaned_nodes.append({
            "id":   nid,
            "t":    str(node.get("t", node.get("name", f"Module {i+1}"))).strip(),
            "time": str(node.get("time", node.get("duration", ""))).strip(),
            "d":    str(node.get("d", node.get("description", ""))).strip(),
            "res":  res,
            "subs": cleaned_subs,
        })

    if not cleaned_nodes:
        raise ValueError("AI output contained no valid nodes after validation.")

    return {
        "career":        str(raw.get("career", raw.get("goal", goal))).strip() or goal,
        "level":         str(raw.get("level", level)).strip() or level,
        "duration":      str(duration).strip(),
        "hours_per_day": int(hours),
        "source":        "ai",
        "nodes":         cleaned_nodes,
        # Legacy alias
        "goal":          str(raw.get("career", raw.get("goal", goal))).strip() or goal,
    }

