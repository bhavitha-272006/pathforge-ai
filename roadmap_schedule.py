"""Shared server-side roadmap time estimates and pace mapping."""

import math
import re
from datetime import date, timedelta


PACE_HOURS = {
    "light": 1,
    "regular": 2,
    "intensive": 3,
}
BASELINE_HOURS_PER_DAY = 2
UNKNOWN_TOPIC_HOURS = 28


def hours_for_pace(pace):
    if not isinstance(pace, str) or pace.strip().lower() not in PACE_HOURS:
        raise ValueError("Pace must be Light, Regular, or Intensive.")
    return PACE_HOURS[pace.strip().lower()]


def normalize_hours_per_day(hours_per_day):
    try:
        hours = int(hours_per_day)
    except (TypeError, ValueError):
        return PACE_HOURS["regular"]
    if hours <= 1:
        return PACE_HOURS["light"]
    if hours == 2:
        return PACE_HOURS["regular"]
    return PACE_HOURS["intensive"]


def pace_for_hours(hours_per_day):
    hours = normalize_hours_per_day(hours_per_day)
    return next(name for name, value in PACE_HOURS.items() if value == hours)


def _parse_topic_hours(value):
    if not isinstance(value, str) or not value.strip():
        return None

    text = value.strip().lower()
    if "ongoing" in text:
        return float(UNKNOWN_TOPIC_HOURS)

    range_match = re.search(
        r"(\d+(?:\.\d+)?)\s*[-–]\s*(\d+(?:\.\d+)?)\s*(hours?|hrs?|days?|weeks?|months?)",
        text,
    )
    if range_match:
        amount = (float(range_match.group(1)) + float(range_match.group(2))) / 2
        unit = range_match.group(3)
    else:
        single_match = re.search(r"(\d+(?:\.\d+)?)\s*(hours?|hrs?|days?|weeks?|months?)", text)
        if not single_match:
            return None
        amount = float(single_match.group(1))
        unit = single_match.group(2)

    if amount <= 0:
        return None
    if unit.startswith(("hour", "hr")):
        return amount
    if unit.startswith("day"):
        return amount * BASELINE_HOURS_PER_DAY
    if unit.startswith("week"):
        return amount * 7 * BASELINE_HOURS_PER_DAY
    if unit.startswith("month"):
        return amount * 4 * 7 * BASELINE_HOURS_PER_DAY
    return None


def _topic_hours(node, progress_map):
    status = progress_map.get(node.get("id"), "not_started")
    node_excluded = status in ("done", "skipped")

    subs = [sub for sub in node.get("subs", []) if isinstance(sub, dict)]
    if not subs:
        hours = _parse_topic_hours(node.get("time"))
        if hours is None:
            hours = float(UNKNOWN_TOPIC_HOURS)
        return hours, 0.0 if node_excluded else hours

    parent_hours = _parse_topic_hours(node.get("time"))
    if parent_hours is not None:
        weights = [
            _parse_topic_hours(sub.get("time")) or float(UNKNOWN_TOPIC_HOURS)
            for sub in subs
        ]
        total_weight = sum(weights)
        remaining_weight = sum(
            weight for sub, weight in zip(subs, weights)
            if not node_excluded
            and progress_map.get(sub.get("id"), "not_started") not in ("done", "skipped")
        )
        remaining = parent_hours * remaining_weight / total_weight
        return parent_hours, remaining

    total = 0.0
    remaining = 0.0
    for sub in subs:
        hours = _parse_topic_hours(sub.get("time"))
        if hours is None:
            hours = float(UNKNOWN_TOPIC_HOURS)
        total += hours
        if (
            not node_excluded
            and progress_map.get(sub.get("id"), "not_started") not in ("done", "skipped")
        ):
            remaining += hours
    return total, remaining


def calculate_roadmap_schedule(roadmap, progress_map=None, hours_per_day=2, today=None):
    """Return all schedule estimates from topic times and current completion state."""
    progress_map = progress_map or {}
    hours_per_day = normalize_hours_per_day(hours_per_day)
    today = today or date.today()

    topics = []
    total_hours = 0.0
    remaining_hours = 0.0
    for node in roadmap.get("nodes", []):
        if not isinstance(node, dict):
            continue
        node_total, node_remaining = _topic_hours(node, progress_map)
        total_hours += node_total
        remaining_hours += node_remaining
        topics.append({
            "node_id": node.get("id", ""),
            "title": node.get("t", "Topic"),
            "total_hours": round(node_total, 2),
            "remaining_hours": round(node_remaining, 2),
        })

    remaining_hours = round(remaining_hours, 2)
    duration_days = math.ceil(remaining_hours / hours_per_day) if remaining_hours else 0
    duration_weeks = math.ceil(remaining_hours / (hours_per_day * 7)) if remaining_hours else 0
    finish_date = today + timedelta(days=duration_days)
    duration = (
        "Complete" if duration_weeks == 0
        else f"{duration_weeks} week" + ("" if duration_weeks == 1 else "s")
    )

    return {
        "pace": pace_for_hours(hours_per_day),
        "hours_per_day": hours_per_day,
        "total_hours": round(total_hours, 2),
        "remaining_hours": remaining_hours,
        "duration_days": duration_days,
        "duration_weeks": duration_weeks,
        "duration": duration,
        "finish_date": finish_date.isoformat(),
        "finish_date_display": finish_date.strftime("%b %d, %Y"),
        "topics": topics,
    }


def apply_schedule_estimate(roadmap, progress_map=None, hours_per_day=None, today=None):
    """Copy a roadmap and attach the canonical estimate for consumers and exports."""
    result = dict(roadmap)
    effective_hours = (
        normalize_hours_per_day(hours_per_day)
        if hours_per_day is not None
        else normalize_hours_per_day(result.get("hours_per_day", 2))
    )
    estimate = calculate_roadmap_schedule(
        result, progress_map, effective_hours, today=today
    )
    result["hours_per_day"] = effective_hours
    result["pace"] = estimate["pace"]
    result["duration"] = estimate["duration"]
    result["schedule_estimate"] = estimate
    return result
