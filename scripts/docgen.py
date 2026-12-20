#!/usr/bin/env python3
"""Generate the tables and call trees that sit between <!-- gen: ... --> and <!-- /gen -->.

verify.py runs this for every region, so the numbers in the material come from real runs.
Run it by hand to preview one region:

    python3 scripts/docgen.py ch02_01_climb_stairs 'calls(climb_recursive(5))'

The first argument is the solutions/ module whose names are available ("-" for none).
The second is one generator call:

    calls(f(args), show_args=[...])
        The recursion tree of the call, with return values; a call whose arguments were
        already seen earlier is marked as repeated.
    printed(f(args))
        Exactly what the call prints, in a text block.
    table(expr)
        expr evaluates to (headers, rows). Besides the solution's names, expr can use
        call_count(f, *args).
"""

from __future__ import annotations

import ast
import contextlib
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def cell(value: object) -> str:
    text = value if isinstance(value, str) else repr(value)
    return text.replace("|", "\\|")


def md_table(headers: list[str], rows: list[list[str]]) -> str:
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    out += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(out)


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


# --------------------------------------------------------------------------- printed


def gen_printed(func, args, kwargs) -> str:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        func(*args, **kwargs)
    return "```text\n" + buf.getvalue().rstrip("\n") + "\n```"


# --------------------------------------------------------------------------- helpers for table(...)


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


HELPERS = {"call_count": call_count}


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
    generators = {"calls": gen_calls, "printed": gen_printed}
    if kind not in generators or len(node.args) != 1 or not isinstance(node.args[0], ast.Call):
        raise SystemExit(f"use calls or printed with f(...), or table(expr): {expr}")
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
