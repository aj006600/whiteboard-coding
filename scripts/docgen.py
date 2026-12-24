#!/usr/bin/env python3
"""Generate the output that sits between <!-- gen: ... --> and <!-- /gen -->.

verify.py runs this for every region, so the pictures in the problem statements come from real runs.
Run it by hand to preview one region:

    python3 scripts/docgen.py ch01_01_right_triangle 'printed(right_triangle_mul(4))'

The first argument is the solutions/ module whose names are available ("-" for none).
The second is one generator call:

    printed(f(args))
        Exactly what the call prints, in a text block.
"""

from __future__ import annotations

import ast
import contextlib
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def gen_printed(func, args, kwargs) -> str:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        func(*args, **kwargs)
    return "```text\n" + buf.getvalue().rstrip("\n") + "\n```"


def evaluate(node: ast.AST, ns: dict):
    return eval(compile(ast.Expression(node), "<gen>", "eval"), ns)


def generate(expr: str, ns: dict) -> str:
    node = ast.parse(expr, mode="eval").body
    if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "printed"
            and len(node.args) == 1 and isinstance(node.args[0], ast.Call)):
        raise SystemExit(f"use printed(f(...)): {expr}")
    target = node.args[0]
    func = evaluate(target.func, ns)
    args = [evaluate(a, ns) for a in target.args]
    kwargs = {k.arg: evaluate(k.value, ns) for k in target.keywords}
    return gen_printed(func, args, kwargs)


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    module, expr = sys.argv[1], sys.argv[2]
    sys.path.insert(0, str(ROOT))
    ns: dict = {}
    if module != "-":
        exec(f"from solutions.{module} import *", ns)
    print(generate(expr, ns))
    return 0


if __name__ == "__main__":
    sys.exit(main())
