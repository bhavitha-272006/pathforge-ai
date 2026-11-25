# project_generator.py
# AI Project Suggestions & Capstone Generator with DB Caching and Multi-Model Fallback
# Schema:
# {"projects": [
#   {"level": "beginner|intermediate|challenge", "title": str, "goal": str,
#    "skills": [str], "steps": [str], "deliverable": str, "est_time": str,
#    "resources": [["title", "https://..."]]}
# ]}

import os
import json
import re
import logging
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

log = logging.getLogger(__name__)

DEFAULT_MODEL = "openai/gpt-oss-20b"
FALLBACK_MODELS = [
    "openai/gpt-oss-20b",
    "qwen/qwen3.8-27b",
    "openai/gpt-oss-120b",
    "llama-3.1-8b-instant",
]
GROQ_MODEL = os.environ.get("GROQ_MODEL", DEFAULT_MODEL)


def _clean_json_str(raw: str) -> str:
    """Strip markdown code fences and non-JSON preamble/suffix."""
    s = raw.strip()
    s = re.sub(r"^```(?:json)?\s*", "", s)
    s = re.sub(r"\s*```$", "", s)
    s = s.strip()
    # Find outermost JSON object or array
    m = re.search(r"(\{.*\}|\[.*\])", s, re.DOTALL)
    if m:
        return m.group(0).strip()
    return s


def get_fallback_projects(topic_title: str, career: str = "Tech Track", level: str = "Beginner", is_capstone: bool = False) -> dict:
    """Return 3 deterministic, safe template projects when AI is unavailable or fails."""
    topic = (topic_title or "Core Module").strip()
    career_clean = (career or "Tech Track").strip()

    if is_capstone:
        return {
            "source": "fallback",
            "projects": [
                {
                    "level": "beginner",
                    "title": f"Foundation Capstone: {topic} Showcase",
                    "goal": f"Build an end-to-end prototype consolidating all core principles of {topic} for {career_clean}.",
                    "skills": [topic, "Project Architecture", "Documentation"],
                    "steps": [
                        "Draft the system flow and key requirements",
                        "Build the functional core modules and test thoroughly",
                        "Add a clean user interface or CLI interaction",
                        "Document the setup instructions in a GitHub README"
                    ],
                    "deliverable": f"Working GitHub repository with tests and walkthrough for {topic}",
                    "est_time": "3-5 hours",
                    "resources": [
                        ["GitHub Flow Documentation", "https://docs.github.com/en/get-started/quickstart/github-flow"],
                        ["Software Design Principles", "https://en.wikipedia.org/wiki/Software_design_pattern"]
                    ]
                },
                {
                    "level": "intermediate",
                    "title": f"Full-Stack Integration: {topic} Platform",
                    "goal": f"Develop an integrated platform combining {topic} sub-modules with real-world data persistence.",
                    "skills": [topic, "API Integration", "Database Design", "Error Handling"],
                    "steps": [
                        "Design database models and RESTful API routes",
                        "Implement business logic handling edge cases",
                        "Connect frontend views with dynamic data binding",
                        "Write unit tests verifying end-to-end operations"
                    ],
                    "deliverable": f"Deployable application with database storage and API documentation",
                    "est_time": "A weekend (10-14 hours)",
                    "resources": [
                        ["MDN Web Development Guides", "https://developer.mozilla.org/en-US/docs/Learn"],
                        ["REST API Design Best Practices", "https://restfulapi.net"]
                    ]
                },
                {
                    "level": "challenge",
                    "title": f"Production Portfolio Capstone: {topic} Enterprise System",
                    "goal": f"Engineer an enterprise-grade portfolio capstone featuring authentication, automated tests, and CI/CD.",
                    "skills": [topic, "System Architecture", "Security & Auth", "CI/CD Deployment"],
                    "steps": [
                        "Design high-level architecture diagram and specifications",
                        "Implement secure authentication and role-based permissions",
                        "Add comprehensive test suite with coverage reporting",
                        "Configure GitHub Actions for automated linting and tests",
                        "Deploy live demo on Render or Vercel and publish open-source repo"
                    ],
                    "deliverable": "Production-ready open source repo with live URL, CI/CD pipeline, and demo video",
                    "est_time": "1-2 weeks (portfolio project)",
                    "resources": [
                        ["GitHub Actions CI/CD Guides", "https://docs.github.com/en/actions"],
                        ["OWASP Security Cheat Sheets", "https://cheatsheetseries.owasp.org"]
                    ]
                }
            ]
        }

    # Standard Topic Projects
    return {
        "source": "fallback",
        "projects": [
            {
                "level": "beginner",
                "title": f"Hands-on Lab: {topic} Fundamentals",
                "goal": f"Build a focused practical script or component to master core concepts of {topic}.",
                "skills": [topic, "Debugging", "Code Quality"],
                "steps": [
                    f"Review core syntax and properties of {topic}",
                    "Write a standalone script or UI component",
                    "Test with standard and edge-case inputs",
                    "Refactor code for clarity and add inline comments"
                ],
                "deliverable": f"Clean runnable code script demonstrating {topic}",
                "est_time": "1-2 hours",
                "resources": [
                    ["Official Documentation & Guides", "https://devdocs.io"],
                    ["FreeCodeCamp Tutorials", "https://www.freecodecamp.org"]
                ]
            },
            {
                "level": "intermediate",
                "title": f"Feature Builder: {topic} Interactive App",
                "goal": f"Create a feature-complete mini-application applying {topic} to solve a real task.",
                "skills": [topic, "State Management", "Modular Architecture"],
                "steps": [
                    "Outline the user requirements and feature list",
                    "Build the core logic and state flow",
                    "Style the interface with responsive styling",
                    "Add input validation and error feedback"
                ],
                "deliverable": f"Complete interactive project repo showcasing {topic}",
                "est_time": "A weekend (6-8 hours)",
                "resources": [
                    ["MDN Web Docs", "https://developer.mozilla.org"],
                    ["Awesome Developer Roadmap Resources", "https://github.com/kamranahmedse/developer-roadmap"]
                ]
            },
            {
                "level": "challenge",
                "title": f"Portfolio Challenge: {topic} Micro-Service or Tool",
                "goal": f"Build a reusable library, CLI tool, or micro-service centered on {topic} for your developer portfolio.",
                "skills": [topic, "API Engineering", "Unit Testing", "Documentation"],
                "steps": [
                    "Define a clear public API or CLI interface",
                    "Implement the service with robust performance",
                    "Write automated test cases achieving >80% coverage",
                    "Publish to GitHub with setup commands, screenshots, and badges"
                ],
                "deliverable": "GitHub repository with documentation, test suite, and portfolio writeup",
                "est_time": "15-20 hours (portfolio grade)",
                "resources": [
                    ["Open Source Guide", "https://opensource.guide/how-to-contribute"],
                    ["Semantic Versioning Guide", "https://semver.org"]
                ]
            }
        ]
    }


def validate_and_repair_projects(raw_data, topic_title: str, career: str = "Tech Track", level: str = "Beginner", is_capstone: bool = False) -> dict:
    """
    Validate and repair project suggestions against schema:
    - Enforce exactly 3 projects with levels: beginner, intermediate, challenge
    - Cap title <= 80, goal <= 300, steps <= 8, deliverable <= 120, est_time <= 40
    - Filter resources to https:// only
    - Fallback on invalid structure
    """
    if not raw_data:
        return get_fallback_projects(topic_title, career, level, is_capstone)

    projects_list = []
    if isinstance(raw_data, dict):
        projects_list = raw_data.get("projects", [])
    elif isinstance(raw_data, list):
        projects_list = raw_data

    if not isinstance(projects_list, list) or len(projects_list) == 0:
        return get_fallback_projects(topic_title, career, level, is_capstone)

    fallback = get_fallback_projects(topic_title, career, level, is_capstone)["projects"]
    target_levels = ["beginner", "intermediate", "challenge"]
    cleaned_projects = []

    for i in range(3):
        fb_proj = fallback[i]
        raw_proj = projects_list[i] if i < len(projects_list) and isinstance(projects_list[i], dict) else {}

        # 1. Level
        lvl = str(raw_proj.get("level", target_levels[i])).strip().lower()
        if lvl not in target_levels:
            lvl = target_levels[i]

        # 2. Title (cap 80)
        title = str(raw_proj.get("title", fb_proj["title"])).strip() or fb_proj["title"]
        title = title[:80]

        # 3. Goal (cap 300)
        goal = str(raw_proj.get("goal", fb_proj["goal"])).strip() or fb_proj["goal"]
        goal = goal[:300]

        # 4. Skills (list, max 6 items, cap 50 each)
        raw_skills = raw_proj.get("skills", fb_proj["skills"])
        skills = []
        if isinstance(raw_skills, list):
            for s in raw_skills[:6]:
                s_str = str(s).strip()[:50]
                if s_str:
                    skills.append(s_str)
        if not skills:
            skills = fb_proj["skills"]

        # 5. Steps (list, max 8 items, cap 150 each)
        raw_steps = raw_proj.get("steps", fb_proj["steps"])
        steps = []
        if isinstance(raw_steps, list):
            for st in raw_steps[:8]:
                st_str = str(st).strip()[:150]
                if st_str:
                    steps.append(st_str)
        if not steps:
            steps = fb_proj["steps"]

        # 6. Deliverable (cap 120)
        deliverable = str(raw_proj.get("deliverable", fb_proj["deliverable"])).strip() or fb_proj["deliverable"]
        deliverable = deliverable[:120]

        # 7. Estimated Time (cap 40)
        est_time = str(raw_proj.get("est_time", fb_proj["est_time"])).strip() or fb_proj["est_time"]
        est_time = est_time[:40]

        # 8. Resources (list of [title, url] with https:// only)
        raw_res = raw_proj.get("resources", fb_proj["resources"])
        resources = []
        if isinstance(raw_res, list):
            for r in raw_res:
                if isinstance(r, (list, tuple)) and len(r) >= 2:
                    r_title = str(r[0]).strip()[:60]
                    r_url = str(r[1]).strip()
                    if r_url.startswith("https://"):
                        resources.append([r_title, r_url])
                elif isinstance(r, dict):
                    r_title = str(r.get("title", "")).strip()[:60]
                    r_url = str(r.get("url", "")).strip()
                    if r_url.startswith("https://"):
                        resources.append([r_title, r_url])
        if not resources:
            resources = fb_proj["resources"]

        cleaned_projects.append({
            "level": lvl,
            "title": title,
            "goal": goal,
            "skills": skills,
            "steps": steps,
            "deliverable": deliverable,
            "est_time": est_time,
            "resources": resources
        })

    return {
        "source": "ai",
        "projects": cleaned_projects
    }


def _generate_with_groq_ai(career: str, level: str, node_title: str, is_capstone: bool = False, sub_topics: list = None) -> dict:
    """Generate 3 project ideas using Groq with multi-model fallback."""
    api_key = os.environ.get("GROQ_API_KEY", "").strip()
    if not api_key:
        log.warning("[ProjectGen] GROQ_API_KEY missing, using fallback projects.")
        return get_fallback_projects(node_title, career, level, is_capstone)

    try:
        from groq import Groq
        client = Groq(api_key=api_key)
    except Exception as e:
        log.warning("[ProjectGen] Groq import/client error (%s), using fallback.", e)
        return get_fallback_projects(node_title, career, level, is_capstone)

    subs_desc = ""
    if is_capstone and sub_topics:
        subs_desc = f"\nThis level includes these completed modules: {', '.join(sub_topics[:8])}. The projects should integrate these concepts into a cohesive capstone."

    system_prompt = (
        "You are an expert tech mentor. Generate EXACTLY 3 practical coding project suggestions to help a student practice their learning.\n"
        "Return ONLY a valid JSON object matching this schema:\n"
        "{\n"
        '  "projects": [\n'
        '    {\n'
        '      "level": "beginner",\n'
        '      "title": "Short Project Title",\n'
        '      "goal": "Clear 1-2 sentence description of what the project accomplishes",\n'
        '      "skills": ["Skill1", "Skill2"],\n'
        '      "steps": ["Step 1", "Step 2", "Step 3"],\n'
        '      "deliverable": "Working GitHub repo with...",\n'
        '      "est_time": "1-2 hours",\n'
        '      "resources": [["Docs", "https://official-docs-url"]]\n'
        '    },\n'
        '    {"level": "intermediate", "title": "...", "goal": "...", "skills": [], "steps": [], "deliverable": "...", "est_time": "A weekend", "resources": [["Tutorial", "https://..."]]},\n'
        '    {"level": "challenge", "title": "...", "goal": "...", "skills": [], "steps": [], "deliverable": "...", "est_time": "1-2 weeks (portfolio)", "resources": [["Guide", "https://..."]]}\n'
        '  ]\n'
        "}\n"
        "Rules:\n"
        "- Exactly 3 projects: 1 beginner (1-2h), 1 intermediate (weekend), 1 challenge (portfolio grade)\n"
        "- All resource URLs MUST start with https://\n"
        "- Return ONLY the JSON object. No markdown fences, no conversational text."
    )

    user_msg = (
        f"Topic: {node_title}\n"
        f"Career: {career}\n"
        f"Level: {level}\n"
        f"Type: {'Capstone Level Project' if is_capstone else 'Topic Practice Project'}"
        f"{subs_desc}\n\n"
        f"Return ONLY the JSON object."
    )

    models_to_try = [GROQ_MODEL] + [m for m in FALLBACK_MODELS if m != GROQ_MODEL]

    for model_name in models_to_try:
        for attempt in range(2):
            try:
                resp = client.chat.completions.create(
                    model=model_name,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_msg}
                    ],
                    temperature=0.3,
                    max_tokens=2200,
                    timeout=30,
                )
                raw = resp.choices[0].message.content or ""
                cleaned = _clean_json_str(raw)
                parsed = json.loads(cleaned)
                validated = validate_and_repair_projects(parsed, node_title, career, level, is_capstone)
                validated["source"] = "ai"
                return validated
            except json.JSONDecodeError as je:
                if attempt == 0:
                    continue
                break
            except Exception as e:
                err_str = str(e)
                if any(k in err_str.lower() for k in ["not found", "404", "decommissioned", "not exist"]):
                    break
                if attempt == 0:
                    continue
                break

    log.warning("[ProjectGen] AI generation failed across candidate models, falling back to template projects.")
    return get_fallback_projects(node_title, career, level, is_capstone)


def get_or_generate_project_suggestions(career: str, level: str, node_title: str, is_capstone: bool = False, sub_topics: list = None) -> dict:
    """
    Get project suggestions from DB cache, or generate via Groq AI and cache in project_suggestions.
    Ensures Groq AI is called at most once per (career, level, node_title).
    """
    from models import db, ProjectSuggestion

    c_norm = (career or "Tech Track").strip()
    l_norm = (level or "Beginner").strip()
    t_norm = (node_title or "Core Module").strip()

    # 1. Check DB Cache
    try:
        existing = ProjectSuggestion.query.filter_by(
            career=c_norm, level=l_norm, node_title=t_norm
        ).first()
        if existing:
            try:
                data = json.loads(existing.projects_json)
                return {
                    "source": existing.source,
                    "projects": data.get("projects", [])
                }
            except Exception:
                pass
    except Exception as e:
        log.warning("[ProjectGen] DB cache lookup failed (%s)", e)

    # 2. Generate via AI (with multi-model fallback and deterministic template fallback)
    result = _generate_with_groq_ai(c_norm, l_norm, t_norm, is_capstone, sub_topics)

    # 3. Save to DB Cache
    try:
        entry = ProjectSuggestion(
            career=c_norm,
            level=l_norm,
            node_title=t_norm,
            projects_json=json.dumps({"projects": result.get("projects", [])}),
            source=result.get("source", "fallback")
        )
        db.session.add(entry)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        log.warning("[ProjectGen] DB cache save error or race condition (%s)", e)

    return result
