import json

from chat import GROQ_MODEL, _get_client
from converters import old_progress_to_node_statuses, skills_to_nodes
from models import NodeProgress, Progress
from roadmap_schedule import normalize_hours_per_day

WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
MAX_TOOL_CALLS = 5


class WeeklyPlanError(Exception):
    """Raised when a weekly plan cannot be generated."""


class WeeklyPlanValidationError(ValueError):
    """Raised when a weekly plan violates server-side constraints."""


def build_study_context(roadmap_entry, user_id):
    roadmap = json.loads(roadmap_entry.roadmap_json)
    if not isinstance(roadmap, dict):
        raise WeeklyPlanError("Roadmap data is invalid.")
    if "nodes" not in roadmap:
        roadmap = skills_to_nodes(roadmap)

    node_rows = NodeProgress.query.filter_by(
        user_id=user_id, roadmap_id=roadmap_entry.id
    ).all()
    if node_rows:
        progress_map = {row.node_id: row.status for row in node_rows}
    else:
        legacy_rows = Progress.query.filter_by(
            user_id=user_id, roadmap_id=roadmap_entry.id
        ).all()
        old_map = {row.skill_name: row.completed for row in legacy_rows}
        progress_map = old_progress_to_node_statuses(old_map, roadmap)

    topics = []
    for node in roadmap.get("nodes", []):
        for item in [node] + node.get("subs", []):
            node_id = item.get("id")
            title = item.get("t")
            if node_id and title:
                topics.append({
                    "node_id": node_id,
                    "title": title,
                    "status": progress_map.get(node_id, "not_started"),
                })

    context = {
        "goal": roadmap.get("career", roadmap.get("goal", roadmap_entry.goal)),
        "level": roadmap.get("level", roadmap_entry.level),
        "hours_per_day": normalize_hours_per_day(roadmap_entry.hours_per_day),
        "topics": topics,
    }
    if not any(topic["status"] not in ("done", "skipped") for topic in topics):
        raise WeeklyPlanError("There are no incomplete topics left to schedule.")
    return context


def validate_weekly_plan(schedule, context):
    if not isinstance(schedule, dict):
        raise WeeklyPlanValidationError("Schedule must be a JSON object.")

    days = schedule.get("days")
    if not isinstance(days, list) or len(days) != len(WEEKDAYS):
        raise WeeklyPlanValidationError("Schedule must contain all seven days.")

    hours_per_day = context.get("hours_per_day")
    if isinstance(hours_per_day, bool) or not isinstance(hours_per_day, int) or hours_per_day < 1:
        raise WeeklyPlanValidationError("Roadmap daily study hours are invalid.")

    eligible_topics = {
        topic["node_id"]: topic["title"]
        for topic in context.get("topics", [])
        if topic.get("status") not in ("done", "skipped")
    }
    normalized_days = []
    task_count = 0

    for expected_day, day in zip(WEEKDAYS, days):
        if not isinstance(day, dict) or day.get("day") != expected_day:
            raise WeeklyPlanValidationError("Schedule days must be Monday through Sunday in order.")
        items = day.get("items")
        if not isinstance(items, list) or len(items) > 4:
            raise WeeklyPlanValidationError(f"{expected_day} must have between zero and four tasks.")

        normalized_items = []
        daily_minutes = 0
        for item in items:
            if not isinstance(item, dict):
                raise WeeklyPlanValidationError(f"{expected_day} contains an invalid task.")
            node_id = item.get("node_id")
            if not isinstance(node_id, str) or node_id not in eligible_topics:
                raise WeeklyPlanValidationError("Schedule references an unknown, completed, or skipped topic.")

            activity = item.get("activity")
            if not isinstance(activity, str) or not activity.strip() or len(activity.strip()) > 300:
                raise WeeklyPlanValidationError("Each task needs an activity between 1 and 300 characters.")

            minutes = item.get("minutes")
            if isinstance(minutes, bool) or not isinstance(minutes, int) or not 15 <= minutes <= 180:
                raise WeeklyPlanValidationError("Task duration must be an integer from 15 to 180 minutes.")

            daily_minutes += minutes
            task_count += 1
            normalized_items.append({
                "node_id": node_id,
                "topic": eligible_topics[node_id],
                "activity": activity.strip(),
                "minutes": minutes,
            })

        if daily_minutes > hours_per_day * 60:
            raise WeeklyPlanValidationError(
                f"{expected_day} exceeds the {hours_per_day}-hour daily limit."
            )
        normalized_days.append({"day": expected_day, "items": normalized_items})

    if task_count == 0:
        raise WeeklyPlanValidationError("Schedule must include at least one study task.")
    if task_count > 21:
        raise WeeklyPlanValidationError("Schedule cannot contain more than 21 tasks.")
    return {"days": normalized_days}


def _tool_definitions():
    return [
        {
            "type": "function",
            "function": {
                "name": "get_study_context",
                "description": "Read the authorized student's roadmap topics and current progress.",
                "parameters": {
                    "type": "object",
                    "properties": {},
                    "additionalProperties": False,
                },
            },
        },
        {
            "type": "function",
            "function": {
                "name": "validate_weekly_plan",
                "description": "Check a proposed schedule against incomplete topics and daily study limits.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "schedule": {
                            "type": "object",
                            "properties": {
                                "days": {
                                    "type": "array",
                                    "items": {
                                        "type": "object",
                                        "properties": {
                                            "day": {"type": "string", "enum": list(WEEKDAYS)},
                                            "items": {
                                                "type": "array",
                                                "maxItems": 3,
                                                "items": {
                                                    "type": "object",
                                                    "properties": {
                                                        "node_id": {"type": "string"},
                                                        "activity": {"type": "string"},
                                                        "minutes": {"type": "integer"},
                                                    },
                                                    "required": ["node_id", "activity", "minutes"],
                                                    "additionalProperties": False,
                                                },
                                            },
                                        },
                                        "required": ["day", "items"],
                                        "additionalProperties": False,
                                    },
                                },
                            },
                            "required": ["days"],
                            "additionalProperties": False,
                        },
                    },
                    "required": ["schedule"],
                    "additionalProperties": False,
                },
            },
        },
    ]


def _execute_tool(name, arguments, context):
    if name == "get_study_context":
        return context
    if name == "validate_weekly_plan":
        try:
            return {"valid": True, "schedule": validate_weekly_plan(arguments.get("schedule"), context)}
        except WeeklyPlanValidationError as error:
            return {"valid": False, "error": str(error)}
    return {"error": f"Unknown tool: {name}"}


def _parse_final_schedule(content):
    cleaned = content.strip()
    if cleaned.startswith("```"):
        lines = cleaned.splitlines()
        language = lines[0].strip()[3:].strip().lower()
        if language not in ("", "json") or len(lines) < 3 or lines[-1].strip() != "```":
            raise WeeklyPlanError("Groq returned an invalid markdown-wrapped schedule.")
        cleaned = "\n".join(lines[1:-1]).strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError as error:
        raise WeeklyPlanError("Groq returned an invalid JSON weekly schedule.") from error


def generate_weekly_plan(context, client=None):
    client = client or _get_client()
    messages = [
        {
            "role": "system",
            "content": (
                "You are a practical study coach. You MUST call get_study_context before planning "
                "and MUST call validate_weekly_plan on your draft before returning it. Schedule only "
                "incomplete topics from that context. Return exactly seven days in Monday-to-Sunday "
                "order, with zero to three tasks per day (no more than 21 tasks total). Each task "
                "must have node_id, activity, and integer minutes from 15 to 180; the daily total "
                "must not exceed hours_per_day. Keep tasks concrete and manageable. If validation "
                "reports an error, revise the plan and validate it again. Return only the validated "
                "schedule as JSON."
            ),
        },
        {
            "role": "user",
            "content": "Create a balanced weekly study schedule for my current roadmap and progress.",
        },
    ]
    tool_calls_used = 0

    while True:
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=messages,
            tools=_tool_definitions(),
            tool_choice="auto",
            temperature=0.2,
            max_tokens=1500,
            reasoning_effort="low",
        )
        message = response.choices[0].message
        calls = message.tool_calls or []

        if not calls:
            content = message.content or ""
            if not content.strip():
                raise WeeklyPlanError("Groq returned an empty weekly schedule.")
            return _parse_final_schedule(content)

        if tool_calls_used + len(calls) > MAX_TOOL_CALLS:
            raise WeeklyPlanError(f"Study coach stopped after the {MAX_TOOL_CALLS}-tool limit.")

        assistant_message = {
            "role": "assistant",
            "content": message.content,
            "tool_calls": [
                {
                    "id": call.id,
                    "type": "function",
                    "function": {
                        "name": call.function.name,
                        "arguments": call.function.arguments,
                    },
                }
                for call in calls
            ],
        }
        messages.append(assistant_message)

        for call in calls:
            tool_calls_used += 1
            try:
                arguments = json.loads(call.function.arguments or "{}")
                if not isinstance(arguments, dict):
                    raise ValueError("Tool arguments must be a JSON object.")
                result = _execute_tool(call.function.name, arguments, context)
            except (json.JSONDecodeError, ValueError) as error:
                result = {"error": str(error)}
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": json.dumps(result),
            })
