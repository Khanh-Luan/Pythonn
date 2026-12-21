# -*- coding: utf-8 -*-
"""Tổng hợp ngân hàng đề thi PyArena (220 TN + 20 Trace + 6 OOP + 10 Chương Lý thuyết) & sinh đề 75p chuẩn."""

import random

from mcq_bank import MCQ_QUESTIONS as BASE_MCQ_QUESTIONS
from mcq_bank_extra import EXTRA_MCQ_QUESTIONS
from oop_bank import OOP_PROBLEMS
from theory_bank import THEORY_CHAPTERS
from trace_bank import TRACE_CHALLENGES

EXAM_GROUP_LABELS = {
    "theory_basic": "Lý thuyết: Khái niệm cơ bản",
    "theory_pkg": "Lý thuyết: Python Packages (NumPy/Matplotlib/Pandas)",
    "prac_output": "Thực hành: Kết quả console / trả về / lưu đồ",
    "prac_chart": "Thực hành: Hình ảnh biểu đồ Matplotlib",
    "prac_fill": "Thực hành: Điền code vào chỗ trống",
    "prac_error": "Thực hành: Tìm dòng báo lỗi khi chạy",
}


def _infer_exam_group(q: dict) -> str:
    if q.get("exam_group"):
        return q["exam_group"]
    topic = q.get("topic", "")
    code = q.get("code") or ""
    qtext = (q.get("question") or "").lower()

    if "[1]" in code or "lỗi ở dòng nào" in qtext or "báo lỗi ở dòng" in qtext:
        return "prac_error"
    if "_____" in code or "điền vào chỗ trống" in qtext:
        return "prac_fill"
    if q.get("image_url"):
        return "prac_chart"
    if topic in ("NumPy & Pandas", "Matplotlib & Biểu đồ"):
        return "prac_output" if code else "theory_pkg"
    if code and any(k in qtext for k in ("kết quả", "in ra", "giá trị", "xuất ra", "output")):
        return "prac_output"
    return "theory_basic"


MCQ_QUESTIONS: list[dict] = []
for raw_q in [*BASE_MCQ_QUESTIONS, *EXTRA_MCQ_QUESTIONS]:
    item = dict(raw_q)
    item["exam_group"] = _infer_exam_group(item)
    MCQ_QUESTIONS.append(item)

MCQ_MAP = {q["id"]: q for q in MCQ_QUESTIONS}
TRACE_MAP = {t["id"]: t for t in TRACE_CHALLENGES}
OOP_PROBLEM_MAP = {p["id"]: p for p in OOP_PROBLEMS}

# Ma trận chuẩn 100% theo đề thi thật: 75 phút, 40 câu TN (7 điểm) + 1 câu tự luận OOP (3 điểm)
# - 20 câu Lý thuyết: 15 khái niệm cơ bản + 5 packages (NumPy, Matplotlib, Pandas)
# - 20 câu Thực hành: 6 console/return/lưu đồ + 2 biểu đồ matplotlib + 6 điền code + 6 tìm dòng lỗi
THEORY_BASIC_TOPIC_QUOTAS = [
    ("Thuật toán & Nhập môn", 2),
    ("Cơ bản & Kiểu dữ liệu", 2),
    ("Rẽ nhánh & Vòng lặp", 2),
    ("Xử lý Chuỗi", 1),
    ("List & Slicing", 2),
    ("Tuple, Set & Dictionary", 1),
    ("Hàm, Phạm vi & Lambda", 2),
    ("Module & Package", 1),
    ("OOP & Class", 2),
]

MOCK_EXAM_SPEC = {
    "duration_minutes": 75,
    "mcq_total": 40,
    "mcq_max_score": 7.0,
    "oop_max_score": 3.0,
    "groups": [
        {"id": "theory_basic", "label": EXAM_GROUP_LABELS["theory_basic"], "quota": 15},
        {"id": "theory_pkg", "label": EXAM_GROUP_LABELS["theory_pkg"], "quota": 5},
        {"id": "prac_output", "label": EXAM_GROUP_LABELS["prac_output"], "quota": 6},
        {"id": "prac_chart", "label": EXAM_GROUP_LABELS["prac_chart"], "quota": 2},
        {"id": "prac_fill", "label": EXAM_GROUP_LABELS["prac_fill"], "quota": 6},
        {"id": "prac_error", "label": EXAM_GROUP_LABELS["prac_error"], "quota": 6},
    ],
}


def get_topics() -> list[str]:
    ordered = [
        "Thuật toán & Nhập môn",
        "Cơ bản & Kiểu dữ liệu",
        "Rẽ nhánh & Vòng lặp",
        "Xử lý Chuỗi",
        "List & Slicing",
        "Tuple, Set & Dictionary",
        "Hàm, Phạm vi & Lambda",
        "Module & Package",
        "OOP & Class",
        "NumPy & Pandas",
        "Matplotlib & Biểu đồ",
    ]
    present = {q["topic"] for q in MCQ_QUESTIONS}
    res = [t for t in ordered if t in present]
    for q in MCQ_QUESTIONS:
        if q["topic"] not in res:
            res.append(q["topic"])
    return res


def generate_mock_exam(oop_problem_id: str | None = None, seed: int | None = None) -> dict:
    """Sinh đề thi thử chuẩn 75 phút: 40 câu TN (7.0đ) theo đúng ma trận + 1 câu tự luận OOP (3.0đ)."""
    rng = random.Random(seed)
    by_group: dict[str, list[dict]] = {}
    for q in MCQ_QUESTIONS:
        by_group.setdefault(q["exam_group"], []).append(q)

    selected: list[dict] = []
    used_ids: set[int] = set()

    def pick_from(pool: list[dict], count: int) -> list[dict]:
        avail = [q for q in pool if q["id"] not in used_ids]
        rng.shuffle(avail)
        chosen = avail[:count]
        for q in chosen:
            used_ids.add(q["id"])
        return chosen

    # 1) 15 câu Lý thuyết khái niệm cơ bản (phủ đều 9 mảng kiến thức cơ bản)
    tb_pool = by_group.get("theory_basic", [])
    tb_chosen: list[dict] = []
    for topic, qta in THEORY_BASIC_TOPIC_QUOTAS:
        tb_chosen.extend(pick_from([q for q in tb_pool if q["topic"] == topic], qta))
    if len(tb_chosen) < 15:
        tb_chosen.extend(pick_from(tb_pool, 15 - len(tb_chosen)))
    selected.extend(tb_chosen[:15])

    # 2) 5 câu Lý thuyết Python packages (NumPy, Matplotlib, Pandas)
    pkg_pool = by_group.get("theory_pkg", [])
    pkg_mpl = pick_from([q for q in pkg_pool if q["topic"] == "Matplotlib & Biểu đồ"], 2)
    pkg_np = pick_from([q for q in pkg_pool if q["topic"] == "NumPy & Pandas"], 3)
    pkg_chosen = pkg_mpl + pkg_np
    if len(pkg_chosen) < 5:
        pkg_chosen.extend(pick_from(pkg_pool, 5 - len(pkg_chosen)))
    selected.extend(pkg_chosen[:5])

    # 3) 6 câu Thực hành kết quả console / giá trị trả về / lưu đồ (ưu tiên có Hàm, Class, NumPy, Pandas, Lưu đồ)
    out_pool = by_group.get("prac_output", [])
    out_chosen: list[dict] = []
    for topic, qta in [
        ("Thuật toán & Nhập môn", 1),
        ("NumPy & Pandas", 2),
        ("OOP & Class", 2),
        ("Hàm, Phạm vi & Lambda", 1),
    ]:
        out_chosen.extend(pick_from([q for q in out_pool if q["topic"] == topic], qta))
    if len(out_chosen) < 6:
        out_chosen.extend(pick_from(out_pool, 6 - len(out_chosen)))
    selected.extend(out_chosen[:6])

    # 4) 2 câu Thực hành hình ảnh biểu đồ Matplotlib
    selected.extend(pick_from(by_group.get("prac_chart", []), 2))

    # 5) 6 câu Thực hành điền code vào chỗ trống
    selected.extend(pick_from(by_group.get("prac_fill", []), 6))

    # 6) 6 câu Thực hành tìm dòng báo lỗi khi chạy
    selected.extend(pick_from(by_group.get("prac_error", []), 6))

    # Nếu vì lý do gì chưa đủ 40 câu, bổ sung từ pool còn lại
    if len(selected) < 40:
        selected.extend(pick_from(MCQ_QUESTIONS, 40 - len(selected)))

    if oop_problem_id and oop_problem_id in OOP_PROBLEM_MAP:
        chosen_oop = OOP_PROBLEM_MAP[oop_problem_id]
    else:
        chosen_oop = rng.choice(OOP_PROBLEMS)

    return {
        "duration_minutes": 75,
        "mcq_max_score": 7.0,
        "oop_max_score": 3.0,
        "question_ids": [q["id"] for q in selected[:40]],
        "oop_problem_id": chosen_oop["id"],
    }
