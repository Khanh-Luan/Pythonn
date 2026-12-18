# -*- coding: utf-8 -*-
"""Tổng hợp ngân hàng đề thi PyArena (120 TN + 15 Trace + 6 OOP) & bộ sinh đề thi thử."""

import random

from mcq_bank import MCQ_QUESTIONS
from oop_bank import OOP_PROBLEMS
from trace_bank import TRACE_CHALLENGES

MCQ_MAP = {q["id"]: q for q in MCQ_QUESTIONS}
TRACE_MAP = {t["id"]: t for t in TRACE_CHALLENGES}
OOP_PROBLEM_MAP = {p["id"]: p for p in OOP_PROBLEMS}

MOCK_EXAM_QUOTAS = {
    "Cơ bản & Kiểu dữ liệu": 6,
    "Rẽ nhánh & Vòng lặp": 6,
    "List & Slicing": 6,
    "Tuple, Set & Dictionary": 6,
    "Hàm, Phạm vi & Lambda": 6,
    "Xử lý Chuỗi": 5,
    "OOP & Class": 9,
    "NumPy & Pandas": 6,
}


def get_topics() -> list[str]:
    seen = set()
    topics = []
    for q in MCQ_QUESTIONS:
        if q["topic"] not in seen:
            seen.add(q["topic"])
            topics.append(q["topic"])
    return topics


def generate_mock_exam(oop_problem_id: str | None = None, seed: int | None = None) -> dict:
    """Sinh đề thi thử gồm đúng 50 câu TN cân đối 8 chuyên đề và 1 câu tự luận OOP."""
    rng = random.Random(seed)
    by_topic: dict[str, list[dict]] = {}
    for q in MCQ_QUESTIONS:
        by_topic.setdefault(q["topic"], []).append(q)

    selected_questions: list[dict] = []
    for topic, quota in MOCK_EXAM_QUOTAS.items():
        pool = list(by_topic.get(topic, []))
        rng.shuffle(pool)
        selected_questions.extend(pool[:quota])

    # Giữ nhóm hoặc trộn nhẹ toàn bộ 50 câu
    rng.shuffle(selected_questions)

    if oop_problem_id and oop_problem_id in OOP_PROBLEM_MAP:
        chosen_oop = OOP_PROBLEM_MAP[oop_problem_id]
    else:
        chosen_oop = rng.choice(OOP_PROBLEMS)

    return {
        "duration_minutes": 90,
        "question_ids": [q["id"] for q in selected_questions],
        "oop_problem_id": chosen_oop["id"],
    }
