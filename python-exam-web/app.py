# -*- coding: utf-8 -*-
"""Backend WSGI chuẩn Python cho nền tảng luyện thi PyArena IPPA233277."""

import json
import os
import socketserver
import sys
from urllib.parse import parse_qs
from wsgiref.simple_server import WSGIRequestHandler, WSGIServer, make_server

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from exam_data import (
    MCQ_MAP,
    MCQ_QUESTIONS,
    OOP_PROBLEM_MAP,
    OOP_PROBLEMS,
    TRACE_CHALLENGES,
    TRACE_MAP,
    generate_mock_exam,
    get_topics,
)
from sandbox import grade_oop_submission, run_user_code

STATIC_DIR = os.path.join(BASE_DIR, "static")
MAX_BODY_BYTES = 65_536

CONTENT_TYPES = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "application/javascript; charset=utf-8",
    ".json": "application/json; charset=utf-8",
    ".svg": "image/svg+xml",
    ".png": "image/png",
}


class ThreadingWSGIServer(socketserver.ThreadingMixIn, WSGIServer):
    daemon_threads = True
    allow_reuse_address = True


class QuietWSGIHandler(WSGIRequestHandler):
    def log_message(self, format, *args):
        sys.stderr.write(f"[PyArena] {self.address_string()} - {format % args}\n")


def _json_response(start_response, status: str, payload: dict):
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    headers = [
        ("Content-Type", "application/json; charset=utf-8"),
        ("Content-Length", str(len(body))),
        ("Cache-Control", "no-store"),
        ("X-Content-Type-Options", "nosniff"),
    ]
    start_response(status, headers)
    return [body]


def _read_json_body(environ) -> tuple[dict | None, str | None]:
    raw_len = environ.get("CONTENT_LENGTH") or "0"
    try:
        length = int(raw_len)
    except ValueError:
        return None, "Content-Length không hợp lệ."

    if length < 0 or length > MAX_BODY_BYTES:
        return None, f"Dữ liệu gửi lên vượt quá giới hạn {MAX_BODY_BYTES // 1024} KB."

    raw_bytes = environ["wsgi.input"].read(length) if length > 0 else b"{}"
    try:
        data = json.loads(raw_bytes.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return None, "Dữ liệu JSON không hợp lệ."

    if not isinstance(data, dict):
        return None, "JSON payload phải là một object."
    return data, None


def _serve_static(start_response, rel_path: str):
    cleaned = rel_path.lstrip("/") or "index.html"
    norm = os.path.normpath(cleaned)
    if norm.startswith("..") or os.path.isabs(norm):
        return _json_response(start_response, "403 Forbidden", {"error": "Forbidden"})

    full_path = os.path.join(STATIC_DIR, norm)
    if not os.path.isfile(full_path):
        return _json_response(start_response, "404 Not Found", {"error": "Not Found"})

    ext = os.path.splitext(full_path)[1].lower()
    ctype = CONTENT_TYPES.get(ext, "application/octet-stream")
    with open(full_path, "rb") as f:
        data = f.read()

    headers = [
        ("Content-Type", ctype),
        ("Content-Length", str(len(data))),
        ("Cache-Control", "no-store"),
        ("X-Content-Type-Options", "nosniff"),
    ]
    start_response("200 OK", headers)
    return [data]


def _public_bootstrap_payload() -> dict:
    questions = [
        {
            "id": q["id"],
            "topic": q["topic"],
            "difficulty": q["difficulty"],
            "question": q["question"],
            "code": q["code"],
            "options": q["options"],
        }
        for q in MCQ_QUESTIONS
    ]
    traces = [
        {
            "id": t["id"],
            "title": t["title"],
            "topic": t["topic"],
            "difficulty": t["difficulty"],
            "code": t["code"],
            "hint": t["hint"],
        }
        for t in TRACE_CHALLENGES
    ]
    oop_problems = [
        {
            "id": p["id"],
            "code_tag": p["code_tag"],
            "title": p["title"],
            "chapter": p["chapter"],
            "badge": p["badge"],
            "difficulty": p["difficulty"],
            "is_exam_focus": p["is_exam_focus"],
            "summary": p["summary"],
            "table_headers": p["table_headers"],
            "specs_table": p["specs_table"],
            "requirements": p["requirements"],
            "uml_diagram": p["uml_diagram"],
            "hints": p["hints"],
            "sample_usage": p["sample_usage"],
            "starter_code": p["starter_code"],
            "tests": [
                {"id": t["id"], "label": t["label"], "points": t["points"]}
                for t in p["test_cases"]
            ],
        }
        for p in OOP_PROBLEMS
    ]
    return {
        "title": "PyArena — Luyện Thi Python IPPA233277",
        "topics": get_topics(),
        "questions": questions,
        "traces": traces,
        "oop_problems": oop_problems,
    }


def _normalize_output(text: str) -> str:
    lines = [ln.rstrip() for ln in text.replace("\r\n", "\n").strip().splitlines()]
    return "\n".join(lines)


def _score_mcq_subset(question_ids: list[int], answers: dict) -> dict:
    correct_count = 0
    topic_stats: dict[str, dict] = {}
    details = []

    target_questions = [MCQ_MAP[qid] for qid in question_ids if qid in MCQ_MAP]
    if not target_questions:
        target_questions = MCQ_QUESTIONS[:50]

    for q in target_questions:
        qid = q["id"]
        topic = q["topic"]
        if topic not in topic_stats:
            topic_stats[topic] = {"topic": topic, "correct": 0, "total": 0}
        topic_stats[topic]["total"] += 1

        selected = answers.get(str(qid))
        if selected is None:
            selected = answers.get(qid)
        if not isinstance(selected, int) or isinstance(selected, bool) or not (0 <= selected < len(q["options"])):
            selected = None

        is_correct = selected == q["answer"]
        if is_correct:
            correct_count += 1
            topic_stats[topic]["correct"] += 1

        details.append({
            "id": qid,
            "topic": topic,
            "selected": selected,
            "correct_answer": q["answer"],
            "is_correct": is_correct,
            "explanation": q["explanation"],
        })

    total = len(target_questions)
    score_10 = round((correct_count / total) * 10, 2) if total else 0.0
    return {
        "correct_count": correct_count,
        "total": total,
        "score_10": score_10,
        "by_topic": list(topic_stats.values()),
        "details": details,
    }


def app(environ, start_response):
    method = (environ.get("REQUEST_METHOD") or "GET").upper()
    path = environ.get("PATH_INFO") or "/"

    if method == "GET" and path in ("/", "/index.html", "/styles.css", "/app.js"):
        return _serve_static(start_response, "index.html" if path == "/" else path)

    if method == "GET" and path == "/api/health":
        return _json_response(
            start_response,
            "200 OK",
            {
                "status": "ok",
                "mcqs": len(MCQ_QUESTIONS),
                "traces": len(TRACE_CHALLENGES),
                "oop_problems": len(OOP_PROBLEMS),
            },
        )

    if method == "GET" and path == "/api/bootstrap":
        return _json_response(start_response, "200 OK", _public_bootstrap_payload())

    if method == "GET" and path == "/api/solution":
        qs = parse_qs(environ.get("QUERY_STRING", ""))
        pid = (qs.get("problem_id") or [""])[0]
        prob = OOP_PROBLEM_MAP.get(pid)
        if prob is None:
            return _json_response(start_response, "404 Not Found", {"error": "Không tìm thấy bài tập OOP."})
        return _json_response(
            start_response,
            "200 OK",
            {"problem_id": pid, "reference_solution": prob["reference_solution"]},
        )

    if method == "POST" and path == "/api/mcq/check":
        data, err = _read_json_body(environ)
        if err:
            return _json_response(start_response, "400 Bad Request", {"error": err})
        qid = data.get("question_id")
        selected = data.get("selected")
        q = MCQ_MAP.get(qid)
        if q is None:
            return _json_response(start_response, "404 Not Found", {"error": "Không tìm thấy câu hỏi."})
        is_correct = isinstance(selected, int) and not isinstance(selected, bool) and selected == q["answer"]
        return _json_response(
            start_response,
            "200 OK",
            {
                "question_id": qid,
                "correct": is_correct,
                "correct_answer": q["answer"],
                "explanation": q["explanation"],
            },
        )

    if method == "POST" and path == "/api/trace/check":
        data, err = _read_json_body(environ)
        if err:
            return _json_response(start_response, "400 Bad Request", {"error": err})
        tid = data.get("trace_id")
        user_out = data.get("user_output", "")
        t = TRACE_MAP.get(tid)
        if t is None:
            return _json_response(start_response, "404 Not Found", {"error": "Không tìm thấy bài trace."})
        correct = _normalize_output(str(user_out)) == _normalize_output(t["expected_output"])
        return _json_response(
            start_response,
            "200 OK",
            {
                "trace_id": tid,
                "correct": correct,
                "expected_output": t["expected_output"],
                "explanation": t["explanation"],
            },
        )

    if method == "POST" and path == "/api/exam/generate":
        data, err = _read_json_body(environ)
        if err:
            return _json_response(start_response, "400 Bad Request", {"error": err})
        pid = data.get("oop_problem_id")
        if pid == "random":
            pid = None
        return _json_response(start_response, "200 OK", generate_mock_exam(oop_problem_id=pid))

    if method == "POST" and path == "/api/exam/submit":
        data, err = _read_json_body(environ)
        if err:
            return _json_response(start_response, "400 Bad Request", {"error": err})
        qids = data.get("question_ids")
        answers = data.get("answers")
        pid = data.get("problem_id", "")
        code = data.get("code", "")
        if not isinstance(qids, list) or not isinstance(answers, dict):
            return _json_response(start_response, "400 Bad Request", {"error": "Thiếu danh sách câu hoặc đáp án."})
        mcq_res = _score_mcq_subset(qids, answers)
        oop_res = grade_oop_submission(pid, code) if pid in OOP_PROBLEM_MAP else None
        oop_score = oop_res["total_score"] if oop_res else 0.0
        combined = round((mcq_res["score_10"] + oop_score) / 2, 2)
        return _json_response(
            start_response,
            "200 OK",
            {
                "mcq": mcq_res,
                "oop": oop_res,
                "combined_score": combined,
            },
        )

    if method == "POST" and path == "/api/run":
        data, err = _read_json_body(environ)
        if err:
            return _json_response(start_response, "400 Bad Request", {"error": err})
        code = data.get("code", "")
        scratch = data.get("scratch_code", "")
        return _json_response(start_response, "200 OK", run_user_code(code, scratch))

    if method == "POST" and path == "/api/grade":
        data, err = _read_json_body(environ)
        if err:
            return _json_response(start_response, "400 Bad Request", {"error": err})
        problem_id = data.get("problem_id", "")
        code = data.get("code", "")
        return _json_response(start_response, "200 OK", grade_oop_submission(problem_id, code))

    return _json_response(
        start_response,
        "404 Not Found",
        {"error": f"Không tìm thấy đường dẫn {method} {path}"},
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    host = os.environ.get("HOST", "0.0.0.0")
    with make_server(
        host,
        port,
        app,
        server_class=ThreadingWSGIServer,
        handler_class=QuietWSGIHandler,
    ) as httpd:
        print(f"PyArena đang chạy tại http://localhost:{port} (nhấn Ctrl+C để dừng)")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nĐã dừng server.")
