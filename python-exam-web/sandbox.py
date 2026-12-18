# -*- coding: utf-8 -*-
"""Sandbox thực thi và chấm điểm mã Python an toàn bằng AST + subprocess cô lập."""

import ast
import json
import os
import subprocess
import sys
import time

from exam_data import OOP_PROBLEM_MAP

MAX_CODE_CHARS = 30_000
MAX_OUTPUT_CHARS = 20_000
EXEC_TIMEOUT_SEC = 4.0

ALLOWED_MODULES = frozenset({
    "abc",
    "collections",
    "copy",
    "dataclasses",
    "datetime",
    "decimal",
    "enum",
    "fractions",
    "functools",
    "itertools",
    "json",
    "math",
    "operator",
    "random",
    "re",
    "statistics",
    "string",
    "typing",
})

FORBIDDEN_BUILTINS = frozenset({
    "__import__",
    "breakpoint",
    "compile",
    "eval",
    "exec",
    "exit",
    "globals",
    "help",
    "input",
    "locals",
    "open",
    "quit",
    "vars",
})

FORBIDDEN_ATTRS = frozenset({
    "__builtins__",
    "__closure__",
    "__code__",
    "__getattribute__",
    "__globals__",
    "__import__",
    "__loader__",
    "__reduce__",
    "__reduce_ex__",
    "__spec__",
    "__subclasses__",
})


def validate_code_ast(code: str) -> str | None:
    """Kiểm tra cú pháp và các lệnh không an toàn trước khi chạy subprocess."""
    if not isinstance(code, str) or not code.strip():
        return "Mã nguồn đang trống."
    if len(code) > MAX_CODE_CHARS:
        return f"Mã nguồn vượt quá giới hạn {MAX_CODE_CHARS:,} ký tự."

    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        line_info = f"dòng {exc.lineno}" if exc.lineno else ""
        return f"SyntaxError ({line_info}): {exc.msg}"

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root_pkg = alias.name.split(".")[0]
                if root_pkg not in ALLOWED_MODULES:
                    return (
                        f"Không được phép import '{alias.name}' trong sandbox. "
                        f"Chỉ hỗ trợ các thư viện chuẩn an toàn (abc, math, datetime, typing, ...)."
                    )
        elif isinstance(node, ast.ImportFrom):
            if node.level and node.level > 0:
                return "Không hỗ trợ relative import trong sandbox."
            if not node.module:
                return "Câu lệnh import không hợp lệ."
            root_pkg = node.module.split(".")[0]
            if root_pkg not in ALLOWED_MODULES:
                return (
                    f"Không được phép import từ '{node.module}' trong sandbox. "
                    f"Chỉ hỗ trợ các thư viện chuẩn an toàn (abc, math, datetime, typing, ...)."
                )
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in FORBIDDEN_BUILTINS:
                return (
                    f"Hàm '{node.func.id}()' không được hỗ trợ trong sandbox trực tuyến "
                    f"(không dùng input() / open() / eval() / exec())."
                )
        elif isinstance(node, ast.Attribute):
            if node.attr in FORBIDDEN_ATTRS:
                return f"Không được phép truy cập thuộc tính nội bộ '{node.attr}'."

    return None


_RUNNER_SCRIPT = r'''
import ast
import builtins
import contextlib
import io
import json
import math
import sys
import time
import traceback

sys.stdin.reconfigure(encoding="utf-8")
sys.stdout.reconfigure(encoding="utf-8")

try:
    import resource
    resource.setrlimit(resource.RLIMIT_CPU, (5, 5))
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024 * 1024, 256 * 1024 * 1024))
except Exception:
    pass

ALLOWED = frozenset({
    "_strptime", "abc", "collections", "copy", "dataclasses", "datetime",
    "decimal", "enum", "fractions", "functools", "itertools", "json",
    "math", "operator", "random", "re", "statistics", "string", "time",
    "typing",
})

def safe_import(name, globals=None, locals=None, fromlist=(), level=0):
    if level != 0:
        raise ImportError("Relative import is not allowed.")
    root = name.split(".")[0]
    if root not in ALLOWED:
        raise ImportError(f"Module '{name}' is not allowed in sandbox.")
    return builtins.__import__(name, globals, locals, fromlist, 0)

SAFE_BUILTIN_NAMES = (
    "abs", "all", "any", "ascii", "bin", "bool", "bytearray", "bytes",
    "callable", "chr", "classmethod", "complex", "dict", "dir", "divmod",
    "enumerate", "filter", "float", "format", "frozenset", "getattr",
    "hasattr", "hash", "hex", "id", "int", "isinstance", "issubclass",
    "iter", "len", "list", "map", "max", "min", "next", "object", "oct",
    "ord", "pow", "print", "property", "range", "repr", "reversed",
    "round", "set", "setattr", "slice", "sorted", "staticmethod", "str",
    "sum", "super", "tuple", "type", "zip",
    "ArithmeticError", "AssertionError", "AttributeError", "BaseException",
    "Exception", "IndexError", "KeyError", "LookupError", "NameError",
    "NotImplementedError", "OverflowError", "RuntimeError", "StopIteration",
    "TypeError", "ValueError", "ZeroDivisionError",
)

safe_builtins = {name: getattr(builtins, name) for name in SAFE_BUILTIN_NAMES}
safe_builtins["__import__"] = safe_import
safe_builtins["__build_class__"] = builtins.__build_class__

def clip(text, limit=20000):
    if len(text) <= limit:
        return text
    return text[:limit] + "\n... [Kết quả quá dài, đã cắt bớt]"

def format_user_traceback(exc):
    tb_lines = traceback.format_exception(type(exc), exc, exc.__traceback__)
    cleaned = [ln for ln in tb_lines if "<string>" not in ln]
    return "".join(cleaned).strip()

raw = sys.stdin.read()
payload = json.loads(raw)
mode = payload["mode"]
code = payload["code"]
tests = payload.get("tests", [])

real_stdout = sys.stdout
buf = io.StringIO()
ns = {
    "__builtins__": safe_builtins,
    "__name__": "__main__" if mode == "run" else "__sandbox__",
}

start_all = time.perf_counter()
try:
    compiled = compile(code, "<solution.py>", "exec")
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        exec(compiled, ns)
except Exception as exc:
    elapsed = round((time.perf_counter() - start_all) * 1000, 1)
    err_msg = format_user_traceback(exc)
    if mode == "run":
        out = {
            "ok": False,
            "stdout": clip(buf.getvalue()),
            "error": clip(err_msg),
            "duration_ms": elapsed,
        }
    else:
        results = [
            {
                "id": t["id"],
                "label": t["label"],
                "points": t["points"],
                "earned": 0.0,
                "passed": False,
                "message": "Không thể chạy test do lỗi khi nạp mã nguồn.",
                "duration_ms": 0.0,
            }
            for t in tests
        ]
        out = {
            "ok": False,
            "total_score": 0.0,
            "max_score": sum(t["points"] for t in tests),
            "passed_count": 0,
            "total_count": len(tests),
            "duration_ms": elapsed,
            "stdout": clip(buf.getvalue()),
            "error": clip(err_msg),
            "results": results,
        }
    real_stdout.write(json.dumps(out, ensure_ascii=True))
    sys.exit(0)

if mode == "run":
    elapsed = round((time.perf_counter() - start_all) * 1000, 1)
    out = {
        "ok": True,
        "stdout": clip(buf.getvalue()),
        "error": "",
        "duration_ms": elapsed,
    }
    real_stdout.write(json.dumps(out, ensure_ascii=True))
    sys.exit(0)

# Mode == "grade"
results = []
total_score = 0.0
passed_count = 0

for t in tests:
    t_start = time.perf_counter()
    test_buf = io.StringIO()
    test_env = {
        "ns": ns,
        "user_code": code,
        "buf": test_buf,
        "math": math,
        "ast": ast,
    }
    try:
        with contextlib.redirect_stdout(test_buf), contextlib.redirect_stderr(test_buf):
            exec(compile(t["code"], f"<test_{t['id']}>", "exec"), test_env)
        earned = float(t["points"])
        total_score += earned
        passed_count += 1
        results.append({
            "id": t["id"],
            "label": t["label"],
            "points": t["points"],
            "earned": earned,
            "passed": True,
            "message": "Đạt yêu cầu.",
            "duration_ms": round((time.perf_counter() - t_start) * 1000, 1),
        })
    except KeyError as exc:
        results.append({
            "id": t["id"],
            "label": t["label"],
            "points": t["points"],
            "earned": 0.0,
            "passed": False,
            "message": f"Thiếu lớp hoặc tên định danh bắt buộc: {exc}",
            "duration_ms": round((time.perf_counter() - t_start) * 1000, 1),
        })
    except AssertionError as exc:
        msg = str(exc).strip() or "Kết quả chưa đúng với yêu cầu của ý này."
        results.append({
            "id": t["id"],
            "label": t["label"],
            "points": t["points"],
            "earned": 0.0,
            "passed": False,
            "message": msg,
            "duration_ms": round((time.perf_counter() - t_start) * 1000, 1),
        })
    except Exception as exc:
        results.append({
            "id": t["id"],
            "label": t["label"],
            "points": t["points"],
            "earned": 0.0,
            "passed": False,
            "message": f"{type(exc).__name__}: {exc}",
            "duration_ms": round((time.perf_counter() - t_start) * 1000, 1),
        })

elapsed = round((time.perf_counter() - start_all) * 1000, 1)
out = {
    "ok": True,
    "total_score": round(total_score, 2),
    "max_score": round(sum(t["points"] for t in tests), 2),
    "passed_count": passed_count,
    "total_count": len(tests),
    "duration_ms": elapsed,
    "stdout": clip(buf.getvalue()),
    "error": "",
    "results": results,
}
real_stdout.write(json.dumps(out, ensure_ascii=True))
'''


def _invoke_subprocess(payload: dict) -> dict:
    env = {
        "PATH": os.environ.get("PATH", ""),
    }
    proc = subprocess.run(
        [sys.executable, "-I", "-B", "-X", "utf8", "-c", _RUNNER_SCRIPT],
        input=json.dumps(payload, ensure_ascii=True),
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=EXEC_TIMEOUT_SEC,
        env=env,
    )
    if not proc.stdout.strip():
        stderr = (proc.stderr or "").strip()
        raise RuntimeError(stderr or "Sandbox không trả về kết quả.")
    return json.loads(proc.stdout)


def run_user_code(code: str, scratch_code: str = "") -> dict:
    """Chạy thử đoạn code Python (có thể kèm đoạn test nhanh) trong sandbox cô lập."""
    ast_err = validate_code_ast(code)
    if ast_err:
        return {
            "ok": False,
            "stdout": "",
            "error": ast_err,
            "duration_ms": 0.0,
        }

    combined = code
    if isinstance(scratch_code, str) and scratch_code.strip():
        scratch_err = validate_code_ast(scratch_code)
        if scratch_err:
            return {
                "ok": False,
                "stdout": "",
                "error": f"Lỗi ở khung Tự chạy thử -> {scratch_err}",
                "duration_ms": 0.0,
            }
        combined = f"{code}\n\n# --- TỰ CHẠY THỬ ---\n{scratch_code}\n"

    try:
        return _invoke_subprocess({"mode": "run", "code": combined})
    except subprocess.TimeoutExpired:
        return {
            "ok": False,
            "stdout": "",
            "error": f"Time Limit Exceeded: Chương trình chạy quá {EXEC_TIMEOUT_SEC:.0f} giây (có thể do vòng lặp vô hạn).",
            "duration_ms": EXEC_TIMEOUT_SEC * 1000,
        }
    except Exception as exc:
        return {
            "ok": False,
            "stdout": "",
            "error": f"Lỗi thực thi sandbox: {exc}",
            "duration_ms": 0.0,
        }


def grade_oop_submission(problem_id: str, code: str) -> dict:
    """Chấm điểm tự động bài tự luận OOP theo danh sách test cases của đề."""
    problem = OOP_PROBLEM_MAP.get(problem_id)
    if problem is None:
        return {
            "ok": False,
            "total_score": 0.0,
            "max_score": 10.0,
            "passed_count": 0,
            "total_count": 0,
            "duration_ms": 0.0,
            "stdout": "",
            "error": f"Không tìm thấy bài tập OOP '{problem_id}'.",
            "results": [],
        }

    tests = problem["test_cases"]
    max_score = round(sum(t["points"] for t in tests), 2)

    ast_err = validate_code_ast(code)
    if ast_err:
        return {
            "ok": False,
            "total_score": 0.0,
            "max_score": max_score,
            "passed_count": 0,
            "total_count": len(tests),
            "duration_ms": 0.0,
            "stdout": "",
            "error": ast_err,
            "results": [
                {
                    "id": t["id"],
                    "label": t["label"],
                    "points": t["points"],
                    "earned": 0.0,
                    "passed": False,
                    "message": "Chưa thể chấm vì mã nguồn có lỗi kiểm tra tĩnh.",
                    "duration_ms": 0.0,
                }
                for t in tests
            ],
        }

    try:
        return _invoke_subprocess({
            "mode": "grade",
            "code": code,
            "tests": [
                {"id": t["id"], "label": t["label"], "points": t["points"], "code": t["code"]}
                for t in tests
            ],
        })
    except subprocess.TimeoutExpired:
        return {
            "ok": False,
            "total_score": 0.0,
            "max_score": max_score,
            "passed_count": 0,
            "total_count": len(tests),
            "duration_ms": EXEC_TIMEOUT_SEC * 1000,
            "stdout": "",
            "error": f"Time Limit Exceeded: Chương trình vượt quá {EXEC_TIMEOUT_SEC:.0f} giây.",
            "results": [
                {
                    "id": t["id"],
                    "label": t["label"],
                    "points": t["points"],
                    "earned": 0.0,
                    "passed": False,
                    "message": "Quá thời gian thực thi cho phép.",
                    "duration_ms": 0.0,
                }
                for t in tests
            ],
        }
    except Exception as exc:
        return {
            "ok": False,
            "total_score": 0.0,
            "max_score": max_score,
            "passed_count": 0,
            "total_count": len(tests),
            "duration_ms": 0.0,
            "stdout": "",
            "error": f"Lỗi hệ thống chấm bài: {exc}",
            "results": [],
        }
