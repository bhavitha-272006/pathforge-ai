# chat.py
# AI Career Chat Assistant using Groq API
# Two modes:
#   1. Roadmap chat  — context-aware, knows the student's current roadmap
#   2. General chat  — answers any career/tech question

import os
import json
from dotenv import load_dotenv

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
#  SYSTEM PROMPTS
# ─────────────────────────────────────────────

ROADMAP_SYSTEM_PROMPT = """
You are PathForge AI Assistant — a friendly, expert career mentor embedded inside
a career roadmap learning platform.

The student is currently working on their {goal} roadmap ({level} level).
Their roadmap covers these topics: {skills}
They have completed: {completed_skills} out of {total_skills} topics so far.

Your job:
- Answer questions about their roadmap, skills, topics, and resources
- Give study tips and motivation
- Explain any concept from their roadmap in simple terms
- Suggest what to focus on next based on their progress
- Answer general programming/tech questions related to their career path

Rules:
- Keep answers concise, friendly, and encouraging
- Use bullet points for lists
- If asked something unrelated to tech/career, politely redirect
- Always address the student encouragingly
- Never make up resource URLs — describe resources instead
""".strip()

GENERAL_SYSTEM_PROMPT = """
You are PathForge AI Assistant — a friendly, expert career counselor and
technical mentor for students learning tech careers.

Your job:
- Answer questions about any tech career path
- Explain programming concepts clearly
- Give study advice and learning strategies
- Help students choose between career options
- Motivate and guide students

Rules:
- Keep answers concise, clear, and beginner-friendly
- Use bullet points for structured answers
- Be encouraging and positive
- If asked something completely off-topic, politely redirect to career/tech topics
- Format code examples with proper indentation
""".strip()


# ─────────────────────────────────────────────
#  GROQ CLIENT & COMPLETION HELPER
# ─────────────────────────────────────────────
def _get_client():
    api_key = os.environ.get("GROQ_API_KEY", "").strip()
    if not api_key:
        raise ValueError("GROQ_API_KEY missing in .env file.")
    try:
        from groq import Groq
        return Groq(api_key=api_key)
    except ImportError:
        raise ImportError("Run: pip install groq")


def _chat_completion_with_fallback(client, messages: list, temperature: float = 0.7, max_tokens: int = 800) -> str:
    """Send chat completion with automatic fallback if primary model is unavailable."""
    models_to_try = [GROQ_MODEL] + [m for m in FALLBACK_MODELS if m != GROQ_MODEL]
    last_err = None

    for model_idx, model_name in enumerate(models_to_try):
        try:
            resp = client.chat.completions.create(
                model       = model_name,
                messages    = messages,
                temperature = temperature,
                max_tokens  = max_tokens,
                reasoning_effort = "low",
            )
            content = resp.choices[0].message.content
            if not content or not content.strip():
                raise ValueError("Groq returned an empty response.")
            return content.strip()
        except Exception as e:
            err_str = str(e)
            last_err = err_str
            if any(k in err_str.lower() for k in ["not found", "404", "decommissioned", "not exist", "access"]):
                next_model = models_to_try[model_idx + 1] if model_idx + 1 < len(models_to_try) else "None"
                print(f"[Chat Warning] Model '{model_name}' unavailable ({err_str[:60]}). Falling back to '{next_model}'...")
                continue
            raise

    raise ValueError(f"Chat failed across available models: {last_err}")


# ─────────────────────────────────────────────
#  ROADMAP CHAT
# ─────────────────────────────────────────────
def roadmap_chat(user_message: str, roadmap: dict,
                 progress_map: dict, history: list) -> str:
    """
    Context-aware chat about the student's current roadmap.
    Supports both new nodes[] and legacy skills[] formats.
    """
    client = _get_client()

    # Build context supporting both nodes format and skills format
    if "nodes" in roadmap:
        skills = [n.get("t", "") for n in roadmap.get("nodes", [])]
        completed = [n.get("t", "") for n in roadmap.get("nodes", []) if progress_map.get(n.get("id")) == "done"]
        pending   = [n.get("t", "") for n in roadmap.get("nodes", []) if progress_map.get(n.get("id")) != "done"]
    else:
        skills = [s["name"] for s in roadmap.get("skills", [])]
        completed = [s for s, done in progress_map.items() if done]
        pending   = [s for s, done in progress_map.items() if not done]

    goal_name = roadmap.get("career", roadmap.get("goal", "Career Track"))

    system = ROADMAP_SYSTEM_PROMPT.format(
        goal             = goal_name,
        level            = roadmap.get("level", ""),
        skills           = ", ".join(skills),
        completed_skills = len(completed),
        total_skills     = len(skills),
    )

    # Add pending skills context
    if pending:
        system += f"\n\nSkills still to complete: {', '.join(pending[:8])}"
    if completed:
        system += f"\nSkills already completed: {', '.join(completed[:8])}"

    # Build message history (last 10 messages to stay within token limits)
    messages = [{"role": "system", "content": system}]
    for msg in history[-10:]:
        messages.append({"role": msg["role"], "content": msg["content"]})
    messages.append({"role": "user", "content": user_message})

    return _chat_completion_with_fallback(client, messages, temperature=0.7, max_tokens=1500)


# ─────────────────────────────────────────────
#  GENERAL CAREER CHAT
# ─────────────────────────────────────────────
def general_chat(user_message: str, history: list) -> str:
    """
    General career/tech chat — no roadmap context needed.
    """
    client = _get_client()

    messages = [{"role": "system", "content": GENERAL_SYSTEM_PROMPT}]
    for msg in history[-10:]:
        messages.append({"role": msg["role"], "content": msg["content"]})
    messages.append({"role": "user", "content": user_message})

    return _chat_completion_with_fallback(client, messages, temperature=0.7, max_tokens=1500)
