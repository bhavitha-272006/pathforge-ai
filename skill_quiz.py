import json

from chat import GROQ_MODEL, _get_client
from planner import _clean_json

QUIZ_LEVELS = ("beginner", "intermediate", "advanced")
QUESTIONS_PER_LEVEL = 2
CHOICES_PER_QUESTION = 4
MAX_TOKENS = 4000


class SkillQuizError(ValueError):
    """Raised when quiz generation or validation fails."""


def validate_quiz(payload):
    if not isinstance(payload, dict) or not isinstance(payload.get("questions"), list):
        raise SkillQuizError("Quiz response must contain a questions array.")

    questions = payload["questions"]
    if len(questions) != len(QUIZ_LEVELS) * QUESTIONS_PER_LEVEL:
        raise SkillQuizError("Quiz must contain exactly six questions.")

    counts = {level: 0 for level in QUIZ_LEVELS}
    normalized = []
    for question in questions:
        if not isinstance(question, dict):
            raise SkillQuizError("Quiz contains an invalid question.")

        level = question.get("level")
        level = level.strip().lower() if isinstance(level, str) else ""
        if level not in counts:
            raise SkillQuizError("Quiz question has an invalid level.")
        counts[level] += 1

        prompt = question.get("question")
        if not isinstance(prompt, str) or not prompt.strip() or len(prompt.strip()) > 500:
            raise SkillQuizError("Each question must contain text up to 500 characters.")

        choices = question.get("choices")
        if (
            not isinstance(choices, list)
            or len(choices) != CHOICES_PER_QUESTION
            or any(not isinstance(choice, str) or not choice.strip() or len(choice.strip()) > 250 for choice in choices)
        ):
            raise SkillQuizError("Each question must have exactly four non-empty choices.")
        choices = [choice.strip() for choice in choices]
        if len({choice.casefold() for choice in choices}) != CHOICES_PER_QUESTION:
            raise SkillQuizError("Question choices must be distinct.")

        answer_index = question.get("answer_index")
        if isinstance(answer_index, bool) or not isinstance(answer_index, int) or not 0 <= answer_index < CHOICES_PER_QUESTION:
            raise SkillQuizError("Each question must have a valid correct answer index.")

        normalized.append({
            "id": "",
            "level": level,
            "question": prompt.strip(),
            "choices": choices,
            "answer_index": answer_index,
        })

    if any(counts[level] != QUESTIONS_PER_LEVEL for level in QUIZ_LEVELS):
        raise SkillQuizError("Quiz must contain two questions per level.")

    ordered = []
    for level in QUIZ_LEVELS:
        ordered.extend(question for question in normalized if question["level"] == level)
    for index, question in enumerate(ordered, start=1):
        question["id"] = f"q{index}"
    return ordered


def parse_quiz_response(content):
    if not isinstance(content, str) or not content.strip():
        raise SkillQuizError("Groq returned an empty quiz.")
    try:
        payload = json.loads(_clean_json(content))
    except json.JSONDecodeError as error:
        raise SkillQuizError("Groq returned invalid quiz JSON.") from error
    return validate_quiz(payload)


def generate_quiz(goal, client=None):
    client = client or _get_client()
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "Create exactly six multiple-choice questions about the user's career goal: "
                    "two beginner, two intermediate, and two advanced. Each question must have "
                    "exactly four distinct choices and one unambiguous correct answer. Return only "
                    "a JSON object shaped as {\"questions\":[{\"level\":\"beginner\","
                    "\"question\":\"...\",\"choices\":[\"...\",\"...\",\"...\",\"...\"],"
                    "\"answer_index\":0}]}. answer_index is zero-based. Do not include explanations."
                ),
            },
            {"role": "user", "content": f"Create the six-question skill quiz for: {goal}"},
        ],
        temperature=0.2,
        max_tokens=MAX_TOKENS,
        reasoning_effort="low",
        response_format={"type": "json_object"},
    )

    choice = response.choices[0]
    if choice.finish_reason == "length":
        raise SkillQuizError("Groq's quiz response was truncated.")
    return parse_quiz_response(choice.message.content)


def public_questions(questions):
    return [
        {
            "id": question["id"],
            "level": question["level"],
            "question": question["question"],
            "choices": question["choices"],
        }
        for question in questions
    ]


def score_quiz(questions, answers):
    scores = {level: 0 for level in QUIZ_LEVELS}
    for question in questions:
        if answers[question["id"]] == question["answer_index"]:
            scores[question["level"]] += 1

    if scores["beginner"] < QUESTIONS_PER_LEVEL:
        suggested_level = "beginner"
    elif scores["intermediate"] == QUESTIONS_PER_LEVEL and scores["advanced"] >= 1:
        suggested_level = "advanced"
    else:
        suggested_level = "intermediate"
    return scores, suggested_level
