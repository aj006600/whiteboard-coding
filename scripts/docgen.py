#!/usr/bin/env python3
"""Generate the tables and call trees that sit between <!-- gen: ... --> and <!-- /gen -->.

verify.py runs this for every region, so the numbers in the material come from real runs.
Run it by hand to preview one region:

    python3 scripts/docgen.py ch03_01_climb_stairs 'trace(climb_two_vars(5), show=["i", "a", "b"])'

The first argument is the solutions/ module whose names are available ("-" for none).
The second is one generator call:

    trace(f(args), show=[...], lines=[...], limit=N, stdout=True, brief=True, labels=[...])
        One row per executed line of that call (recursive calls are not followed):
        the line, what a condition evaluated to (or the return value, or that a for loop
        ended), then each `show` expression right after the line ran.
        lines: only keep rows for these source lines (exact text, stripped).
        limit: stop after N rows (for loops that never end).
        stdout: add a column with everything printed so far.
        brief: only the `show` values, no step / line / code / result columns, and no row for
               the final "loop ended" check; with lines=, a plain hand-calculation table.
        labels: column names to use instead of the `show` expressions.
    calls(f(args), show_args=[...])
        The recursion tree of the call, with return values; a call whose arguments were
        already seen earlier is marked as repeated.
    shape(f(args), cols=[...])
        One row per printed line. cols from: i, lead, marks, inner, width, text.
    printed(f(args))
        Exactly what the call prints, in a text block.
    table(expr)
        expr evaluates to (headers, rows). Besides the solution's names, expr can use
        step_orders(n, steps), by_last_step(n, steps) and call_count(f, *args).
"""

from __future__ import annotations

import ast
import contextlib
import copy
import inspect
import io
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SHAPE_HEADERS = {
    "i": "第 i 行",
    "lead": "前面空格",
    "marks": "符號數",
    "inner": "中間空格",
    "width": "整行長度",
    "text": "印出（· 是空格）",
}
CONDITION_STARTS = ("if ", "elif ", "while ")


class _Stop(Exception):
    pass


def cell(value: object) -> str:
    text = value if isinstance(value, str) else repr(value)
    return text.replace("|", "\\|")


def code_cell(text: str) -> str:
    return "`" + text.replace("|", "\\|") + "`"


def md_table(headers: list[str], rows: list[list[str]]) -> str:
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    out += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(out)


# --------------------------------------------------------------------------- trace


def condition_of(line: str) -> str | None:
    if line.startswith(CONDITION_STARTS) and line.endswith(":"):
        return line.split(" ", 1)[1][:-1]
    return None


def loop_bodies(func) -> dict[int, tuple[int, int]]:
    src, first = inspect.getsourcelines(func)
    tree = ast.parse(textwrap.dedent("".join(src)))
    bodies = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.For):
            bodies[node.lineno + first - 1] = (node.body[0].lineno + first - 1, node.body[-1].end_lineno + first - 1)
    return bodies


def gen_trace(func, args, kwargs, show=(), lines=None, limit=None, stdout=False, brief=False, labels=None) -> str:
    code = func.__code__
    src, first = inspect.getsourcelines(func)
    text = {first + k: line.strip() for k, line in enumerate(src)}
    if lines is not None:
        unknown = [ln for ln in lines if ln not in text.values()]
        if unknown:
            raise SystemExit(f"lines not found in {func.__name__}: {unknown}")
    loops = loop_bodies(func)
    rows: list[list[str]] = []
    state: dict = {"top": None, "prev": None, "result": ""}
    buf = io.StringIO()

    def snapshot(frame) -> list[str]:
        local = dict(frame.f_locals)
        vals = []
        for expr in show:
            try:
                value = eval(expr, frame.f_globals, local)
                vals.append(cell(value if brief else repr(value)))
            except Exception:
                vals.append("")
        if stdout:
            vals.append(cell(repr(buf.getvalue())))
        return vals

    def emit(frame, result: str) -> None:
        lineno = state["prev"]
        state["prev"] = None
        if lines is not None and text[lineno] not in lines:
            return
        rows.append([str(len(rows) + 1), str(lineno - first + 1), code_cell(text[lineno]), result, *snapshot(frame)])
        if limit is not None and len(rows) >= limit:
            raise _Stop

    def local(frame, event, arg):
        if frame is not state["top"]:
            return local
        if state["prev"] is not None:
            result = state["result"]
            prev = state["prev"]
            if prev in loops and event == "line":
                lo, hi = loops[prev]
                if not lo <= frame.f_lineno <= hi:
                    result = "迴圈結束"
            elif prev in loops and event == "return":
                result = "迴圈結束"
            if event == "return" and text[prev].startswith("return"):
                result = cell(repr(arg))
            emit(frame, result)
        if event == "line":
            state["prev"] = frame.f_lineno
            state["result"] = ""
            cond = condition_of(text[frame.f_lineno])
            if cond is not None:
                try:
                    local_copy = copy.deepcopy(dict(frame.f_locals))
                    state["result"] = repr(bool(eval(cond, frame.f_globals, local_copy)))
                except Exception:
                    state["result"] = ""
        return local

    def global_trace(frame, event, arg):
        if frame.f_code is code and state["top"] is None:
            state["top"] = frame
            return local
        return None

    stopped = False
    with contextlib.redirect_stdout(buf):
        sys.settrace(global_trace)
        try:
            func(*args, **kwargs)
        except _Stop:
            stopped = True
        finally:
            sys.settrace(None)
    if labels is not None and len(labels) != len(show):
        raise SystemExit("labels must have one name per show expression")
    names = list(labels or show) + (["已印出"] if stdout else [])
    if brief:
        table = md_table(names, [row[4:] for row in rows if row[3] != "迴圈結束"])
    else:
        table = md_table(["步驟", "行", "這一行", "結果", *names], rows)
    if stopped:
        table += f"\n\n（追蹤到第 {limit} 步就停下來，實際上會一直跑下去）"
    return table


# --------------------------------------------------------------------------- calls


def gen_calls(func, args, kwargs, show_args=None) -> str:
    code = func.__code__
    names = code.co_varnames[: code.co_argcount + code.co_kwonlyargcount]
    roots: list[dict] = []
    stack: list[dict] = []

    def local(frame, event, arg):
        if event == "return":
            stack.pop()["ret"] = arg
        return local

    def global_trace(frame, event, arg):
        if frame.f_code is not code:
            return None
        params = [frame.f_locals[n] for n in names if show_args is None or n in show_args]
        node = {"args": ", ".join(repr(v) for v in params), "children": [], "ret": None}
        (stack[-1]["children"] if stack else roots).append(node)
        stack.append(node)
        return local

    sys.settrace(global_trace)
    try:
        func(*args, **kwargs)
    finally:
        sys.settrace(None)

    out: list[str] = []
    seen: set[str] = set()
    counts = {"calls": 0, "repeated": 0}

    def walk(node: dict, prefix: str, connector: str, child_prefix: str) -> None:
        counts["calls"] += 1
        mark = ""
        if node["args"] in seen:
            mark = "   ← 重複"
            counts["repeated"] += 1
        seen.add(node["args"])
        out.append(f"{prefix}{connector}{code.co_name}({node['args']}) → {node['ret']!r}{mark}")
        kids = node["children"]
        for k, kid in enumerate(kids):
            last = k == len(kids) - 1
            walk(kid, prefix + child_prefix, "└── " if last else "├── ", "    " if last else "│   ")

    for root in roots:
        walk(root, "", "", "")
    summary = f"共呼叫 {counts['calls']} 次"
    if counts["repeated"]:
        summary += f"，其中 {counts['repeated']} 次的參數之前已經算過"
    return "```text\n" + "\n".join(out) + "\n\n" + summary + "\n```"


# --------------------------------------------------------------------------- shape


def gen_shape(func, args, kwargs, cols=("i", "lead", "marks", "text")) -> str:
    unknown = [c for c in cols if c not in SHAPE_HEADERS]
    if unknown:
        raise SystemExit(f"unknown shape columns: {unknown}")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        func(*args, **kwargs)
    printed = buf.getvalue().split("\n")
    if printed and printed[-1] == "":
        printed.pop()
    rows = []
    for i, line in enumerate(printed, 1):
        body = line.strip(" ")
        marks = sum(1 for ch in line if ch != " ")
        values = {
            "i": str(i),
            "lead": str(len(line) - len(line.lstrip(" "))),
            "marks": str(marks),
            "inner": str(len(body) - marks),
            "width": str(len(line)),
            "text": code_cell(line.replace(" ", "·")),
        }
        rows.append([values[c] for c in cols])
    return md_table([SHAPE_HEADERS[c] for c in cols], rows)


# --------------------------------------------------------------------------- printed


def gen_printed(func, args, kwargs) -> str:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        func(*args, **kwargs)
    return "```text\n" + buf.getvalue().rstrip("\n") + "\n```"


# --------------------------------------------------------------------------- helpers for table(...)


def step_orders(n: int, steps=(1, 2)) -> list[str]:
    """Every way to climb n stairs, written like '1+2+1'."""
    if n == 0:
        return [""]
    out = []
    for s in steps:
        if s <= n:
            out += [f"{s}+{rest}" if rest else f"{s}" for rest in step_orders(n - s, steps)]
    return out


def by_last_step(n: int, steps=(1, 2)):
    """Group the ways to climb n stairs by their last step."""
    rows = []
    for s in steps:
        if s > n:
            continue
        before = [o.rsplit("+", 1)[0] if "+" in o else "（原地）" for o in step_orders(n, steps)
                  if o == str(s) or o.endswith(f"+{s}")]
        rows.append([f"跨 {s} 階（從第 {n - s} 階上來）", "、".join(before), len(before)])
    return ["最後一步", "去掉最後一步之後", "幾種"], rows


def call_count(func, *args) -> int:
    """How many times func's own code runs during func(*args), recursive calls included."""
    code = func.__code__
    count = 0

    def tracer(frame, event, arg):
        nonlocal count
        if frame.f_code is code:
            count += 1
        return None

    sys.settrace(tracer)
    try:
        func(*args)
    finally:
        sys.settrace(None)
    return count


HELPERS = {"step_orders": step_orders, "by_last_step": by_last_step, "call_count": call_count}


# --------------------------------------------------------------------------- main


def evaluate(node: ast.AST, ns: dict):
    return eval(compile(ast.Expression(node), "<gen>", "eval"), ns)


def generate(expr: str, ns: dict) -> str:
    node = ast.parse(expr, mode="eval").body
    if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)):
        raise SystemExit(f"not a generator call: {expr}")
    kind = node.func.id
    options = {k.arg: ast.literal_eval(k.value) for k in node.keywords}
    if kind == "table":
        headers, rows = evaluate(node.args[0], ns)
        return md_table([str(h) for h in headers], [[cell(v) for v in row] for row in rows])
    generators = {"trace": gen_trace, "calls": gen_calls, "shape": gen_shape, "printed": gen_printed}
    if kind not in generators or len(node.args) != 1 or not isinstance(node.args[0], ast.Call):
        raise SystemExit(f"use trace, calls, shape or printed with f(...), or table(expr): {expr}")
    target = node.args[0]
    func = evaluate(target.func, ns)
    args = [evaluate(a, ns) for a in target.args]
    kwargs = {k.arg: evaluate(k.value, ns) for k in target.keywords}
    return generators[kind](func, args, kwargs, **options)


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    module, expr = sys.argv[1], sys.argv[2]
    sys.path.insert(0, str(ROOT))
    ns: dict = dict(HELPERS)
    if module != "-":
        exec(f"from solutions.{module} import *", ns)
    print(generate(expr, ns))
    return 0


if __name__ == "__main__":
    sys.exit(main())
