# -*- coding: utf-8 -*-
"""Backend WSGI hiệu năng cao (pre-gzip + ETag + Sandbox Python) cho PyArena IPPA233277."""

import gzip
import hashlib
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
    EXAM_GROUP_LABELS,
    MCQ_MAP,
    MCQ_QUESTIONS,
    MOCK_EXAM_SPEC,
    OOP_PROBLEM_MAP,
    OOP_PROBLEMS,
    THEORY_CHAPTERS,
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
    ".webp": "image/webp",
    ".ico": "image/x-icon",
}

COMPRESSIBLE_EXTS = frozenset({".html", ".css", ".js", ".json", ".svg"})


class ThreadingWSGIServer(socketserver.ThreadingMixIn, WSGIServer):
    daemon_threads = True
    allow_reuse_address = True


class QuietWSGIHandler(WSGIRequestHandler):
    def log_message(self, format, *args):
        sys.stderr.write(f"[PyArena] {self.address_string()} - {format % args}\n")


def _build_bootstrap_payload() -> dict:
    questions = [
        {
            "id": q["id"],
            "topic": q["topic"],
            "exam_group": q["exam_group"],
            "difficulty": q["difficulty"],
            "question": q["question"],
            "code": q.get("code"),
            "image_url": q.get("image_url"),
            "svg_id": q.get("svg_id"),
            "options": q["options"],
            "answer": q["answer"],
            "explanation": q["explanation"],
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
            "expected_output": t["expected_output"],
            "explanation": t["explanation"],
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
        "title": "PyArena — Lý Thuyết & Ôn Thi Python IPPA233277",
        "topics": get_topics(),
        "exam_groups": EXAM_GROUP_LABELS,
        "exam_spec": MOCK_EXAM_SPEC,
        "theory_chapters": THEORY_CHAPTERS,
        "questions": questions,
        "traces": traces,
        "oop_problems": oop_problems,
    }


def _make_cached_blob(raw_bytes: bytes, content_type: str, compressible: bool) -> dict:
    etag = f'"{hashlib.sha256(raw_bytes).hexdigest()[:16]}"'
    gz = gzip.compress(raw_bytes, compresslevel=6) if compressible and len(raw_bytes) > 512 else None
    return {
        "raw": raw_bytes,
        "gz": gz,
        "etag": etag,
        "ctype": content_type,
    }


# Cache bootstrap JSON & static assets in memory at startup for zero disk/CPU overhead
_BOOTSTRAP_BLOB = _make_cached_blob(
    json.dumps(_build_bootstrap_payload(), ensure_ascii=False, separators=(",", ":")).encode("utf-8"),
    "application/json; charset=utf-8",
    True,
)
_STATIC_CACHE: dict[str, tuple[float, dict]] = {}


def _send_blob(environ, start_response, blob: dict, cache_control: str):
    if environ.get("HTTP_IF_NONE_MATCH") == blob["etag"]:
        start_response(
            "304 Not Modified",
            [
                ("ETag", blob["etag"]),
                ("Cache-Control", cache_control),
                ("Vary", "Accept-Encoding"),
            ],
        )
        return [b""]

    accept_enc = (environ.get("HTTP_ACCEPT_ENCODING") or "").lower()
    use_gz = blob["gz"] is not None and "gzip" in accept_enc
    body = blob["gz"] if use_gz else blob["raw"]
    headers = [
        ("Content-Type", blob["ctype"]),
        ("Content-Length", str(len(body))),
        ("ETag", blob["etag"]),
        ("Cache-Control", cache_control),
        ("Vary", "Accept-Encoding"),
        ("X-Content-Type-Options", "nosniff"),
    ]
    if use_gz:
        headers.append(("Content-Encoding", "gzip"))
    start_response("200 OK", headers)
    return [body]


def _json_response(environ, start_response, status: str, payload: dict, cache_control: str = "no-cache"):
    raw = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    accept_enc = (environ.get("HTTP_ACCEPT_ENCODING") or "").lower()
    use_gz = len(raw) > 512 and "gzip" in accept_enc
    body = gzip.compress(raw, compresslevel=5) if use_gz else raw
    headers = [
        ("Content-Type", "application/json; charset=utf-8"),
        ("Content-Length", str(len(body))),
        ("Cache-Control", cache_control),
        ("Vary", "Accept-Encoding"),
        ("X-Content-Type-Options", "nosniff"),
    ]
    if use_gz:
        headers.append(("Content-Encoding", "gzip"))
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


def _serve_static(environ, start_response, rel_path: str):
    cleaned = rel_path.lstrip("/") or "index.html"
    norm = os.path.normpath(cleaned)
    if norm.startswith("..") or os.path.isabs(norm):
        return _json_response(environ, start_response, "403 Forbidden", {"error": "Forbidden"})

    full_path = os.path.join(STATIC_DIR, norm)
    if not os.path.isfile(full_path):
        return _json_response(environ, start_response, "404 Not Found", {"error": "Not Found"})

    ext = os.path.splitext(full_path)[1].lower()
    mtime = os.path.getmtime(full_path)
    cached = _STATIC_CACHE.get(full_path)
    if cached is None or cached[0] != mtime:
        with open(full_path, "rb") as f:
            raw = f.read()
        blob = _make_cached_blob(raw, CONTENT_TYPES.get(ext, "application/octet-stream"), ext in COMPRESSIBLE_EXTS)
        _STATIC_CACHE[full_path] = (mtime, blob)
    else:
        blob = cached[1]

    qs = environ.get("QUERY_STRING", "")
    if ext == ".html":
        cc = "no-cache"
    elif ext in (".png", ".webp", ".svg", ".ico") or "v=" in qs:
        cc = "public, max-age=31536000, immutable"
    else:
        cc = "public, max-age=3600"
    return _send_blob(environ, start_response, blob, cc)


def _normalize_output(text: str) -> str:
    lines = [ln.rstrip() for ln in text.replace("\r\n", "\n").strip().splitlines()]
    return "\n".join(lines)


def _score_mcq_subset(question_ids: list[int], answers: dict) -> dict:
    correct_count = 0
    topic_stats: dict[str, dict] = {}
    group_stats: dict[str, dict] = {}
    details = []

    target_questions = [MCQ_MAP[qid] for qid in question_ids if qid in MCQ_MAP]
    if not target_questions:
        target_questions = MCQ_QUESTIONS[:40]

    for q in target_questions:
        qid = q["id"]
        topic = q["topic"]
        grp = q["exam_group"]
        topic_stats.setdefault(topic, {"topic": topic, "correct": 0, "total": 0})["total"] += 1
        group_stats.setdefault(
            grp, {"group": grp, "label": EXAM_GROUP_LABELS.get(grp, grp), "correct": 0, "total": 0}
        )["total"] += 1

        selected = answers.get(str(qid))
        if selected is None:
            selected = answers.get(qid)
        if not isinstance(selected, int) or isinstance(selected, bool) or not (0 <= selected < len(q["options"])):
            selected = None

        is_correct = selected == q["answer"]
        if is_correct:
            correct_count += 1
            topic_stats[topic]["correct"] += 1
            group_stats[grp]["correct"] += 1

        details.append({
            "id": qid,
            "topic": topic,
            "exam_group": grp,
            "selected": selected,
            "correct_answer": q["answer"],
            "is_correct": is_correct,
            "explanation": q["explanation"],
        })

    total = len(target_questions)
    score_7 = round((correct_count / total) * 7.0, 2) if total else 0.0
    score_10 = round((correct_count / total) * 10.0, 2) if total else 0.0
    return {
        "correct_count": correct_count,
        "total": total,
        "score_7": score_7,
        "score_10": score_10,
        "by_topic": list(topic_stats.values()),
        "by_group": list(group_stats.values()),
        "details": details,
    }


def app(environ, start_response):
    method = (environ.get("REQUEST_METHOD") or "GET").upper()
    path = environ.get("PATH_INFO") or "/"

    if method == "GET" and (
        path in ("/", "/index.html", "/styles.css", "/app.js", "/diagrams.js")
        or path.startswith("/charts/")
    ):
        return _serve_static(environ, start_response, "index.html" if path == "/" else path)

    if method == "GET" and path == "/api/health":
        return _json_response(
            environ,
            start_response,
            "200 OK",
            {
                "status": "ok",
                "version": "3.0",
                "theory_chapters": len(THEORY_CHAPTERS),
                "mcqs": len(MCQ_QUESTIONS),
                "traces": len(TRACE_CHALLENGES),
                "oop_problems": len(OOP_PROBLEMS),
            },
        )

    if method == "GET" and path == "/api/bootstrap":
        return _send_blob(environ, start_response, _BOOTSTRAP_BLOB, "public, max-age=120")

    if method == "GET" and path == "/api/solution":
        qs = parse_qs(environ.get("QUERY_STRING", ""))
        pid = (qs.get("problem_id") or [""])[0]
        prob = OOP_PROBLEM_MAP.get(pid)
        if prob is None:
            return _json_response(environ, start_response, "404 Not Found", {"error": "Không tìm thấy bài tập OOP."})
        return _json_response(
            environ,
            start_response,
            "200 OK",
            {"problem_id": pid, "reference_solution": prob["reference_solution"]},
            cache_control="public, max-age=3600",
        )

    if method == "POST" and path == "/api/mcq/check":
        data, err = _read_json_body(environ)
        if err:
            return _json_response(environ, start_response, "400 Bad Request", {"error": err})
        qid = data.get("question_id")
        selected = data.get("selected")
        q = MCQ_MAP.get(qid)
        if q is None:
            return _json_response(environ, start_response, "404 Not Found", {"error": "Không tìm thấy câu hỏi."})
        is_correct = isinstance(selected, int) and not isinstance(selected, bool) and selected == q["answer"]
        return _json_response(
            environ,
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
            return _json_response(environ, start_response, "400 Bad Request", {"error": err})
        tid = data.get("trace_id")
        user_out = data.get("user_output", "")
        t = TRACE_MAP.get(tid)
        if t is None:
            return _json_response(environ, start_response, "404 Not Found", {"error": "Không tìm thấy bài trace."})
        correct = _normalize_output(str(user_out)) == _normalize_output(t["expected_output"])
        return _json_response(
            environ,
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
            return _json_response(environ, start_response, "400 Bad Request", {"error": err})
        pid = data.get("oop_problem_id")
        if pid == "random":
            pid = None
        return _json_response(environ, start_response, "200 OK", generate_mock_exam(oop_problem_id=pid))

    if method == "POST" and path == "/api/exam/submit":
        data, err = _read_json_body(environ)
        if err:
            return _json_response(environ, start_response, "400 Bad Request", {"error": err})
        qids = data.get("question_ids")
        answers = data.get("answers")
        pid = data.get("problem_id", "")
        code = data.get("code", "")
        if not isinstance(qids, list) or not isinstance(answers, dict):
            return _json_response(environ, start_response, "400 Bad Request", {"error": "Thiếu danh sách câu hoặc đáp án."})
        mcq_res = _score_mcq_subset(qids, answers)
        oop_res = grade_oop_submission(pid, code) if pid in OOP_PROBLEM_MAP else None
        oop_raw_10 = oop_res["total_score"] if oop_res else 0.0
        oop_max = oop_res["max_score"] if (oop_res and oop_res.get("max_score")) else 10.0
        oop_score_3 = round((oop_raw_10 / oop_max) * 3.0, 2) if oop_max else 0.0
        combined = round(mcq_res["score_7"] + oop_score_3, 2)
        return _json_response(
            environ,
            start_response,
            "200 OK",
            {
                "mcq": mcq_res,
                "oop": oop_res,
                "oop_score_3": oop_score_3,
                "combined_score": combined,
            },
        )

    if method == "POST" and path == "/api/run":
        data, err = _read_json_body(environ)
        if err:
            return _json_response(environ, start_response, "400 Bad Request", {"error": err})
        code = data.get("code", "")
        scratch = data.get("scratch_code", "")
        return _json_response(environ, start_response, "200 OK", run_user_code(code, scratch))

    if method == "POST" and path == "/api/grade":
        data, err = _read_json_body(environ)
        if err:
            return _json_response(environ, start_response, "400 Bad Request", {"error": err})
        problem_id = data.get("problem_id", "")
        code = data.get("code", "")
        return _json_response(environ, start_response, "200 OK", grade_oop_submission(problem_id, code))

    return _json_response(
        environ,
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
        print(f"PyArena v3 đang chạy tại http://localhost:{port} (nhấn Ctrl+C để dừng)")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nĐã dừng server.")
