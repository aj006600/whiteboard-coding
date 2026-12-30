#!/usr/bin/env python3
"""Check the whole repo: run the tests and every code block and generated table in the material.

Usage:
    uv run --python 3.13 --no-project scripts/verify.py               # check everything
    uv run --python 3.13 --no-project scripts/verify.py --update      # rewrite outputs and tables from real runs
    uv run --python 3.13 --no-project scripts/verify.py 01-patterns.md          # only this file
    uv run --python 3.13 --no-project scripts/verify.py --no-tests 01-patterns.md  # skip the tests too

What is checked:
    1. Every solutions/X.py has practice/X.py (same functions, same parameters) and tests/test_X.py.
    2. All tests pass against solutions/.
    3. Every ```python block in the Markdown files runs in a fresh process.
       After <!-- solution: X --> (until the next # or ## heading) a block can use every name
       in solutions/X.py, and any function it defines with the same name as one in that file
       must be identical to it. Every function in solutions/ must be shown somewhere.
    4. Output sections hold exactly what the block printed:
           <!-- output -->
           ```text
           ...
           ```
           <!-- /output -->
       A section right after a block is that block's output. A section inside <details> belongs
       to the blocks above the <details> that print something, in order.
    5. Regions between <!-- gen: ... --> and <!-- /gen --> are exactly what scripts/docgen.py
       produces (the printed pictures in the problem statements).
    6. Links to other files and to headings (#anchor, GitHub style) point to something that exists.
    7. Problem sections (a ## section with "### 題目") carry 【必考】, 【常考】 or 【加分】. The only
       heading is "### 題目"; after it come the folds 解法 and, optionally, 變化題. The folds hold
       only labels (with the complexity in brackets), code and outputs: no prose.

Markers on the line before a ```python block:
    <!-- verify: error IndexError -->  the block must stop with this exception; its output ends
                                       with the last line of the traceback ("IndexError: ...")
    <!-- verify: skip <reason> -->     never run (for example an infinite loop)

Each block and region runs twice, with PYTHONHASHSEED 0 and 1, so output that depends on the
order of a set of strings is reported.
"""

from __future__ import annotations

import argparse
import ast
import difflib
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_VERSION = (3, 13)

FENCE_OPEN = re.compile(r"^(`{3,})([\w+-]*)\s*$")
MARKER = re.compile(r"^<!--\s*verify:\s*([\w-]+)\s*(.*?)\s*-->\s*$")
SOLUTION = re.compile(r"^<!--\s*solution:\s*(\w+)\s*-->\s*$")
GEN_OPEN = re.compile(r"^<!--\s*gen:\s*(.+?)\s*-->\s*$")
GEN_CLOSE = "<!-- /gen -->"
HEADING = re.compile(r"^(#{1,6})\s")
OUTPUT_BEGIN = "<!-- output -->"
OUTPUT_END = "<!-- /output -->"

PARTS = ["題目"]
FOLDS = (["思路", "解法"], ["思路", "解法", "變化題"])
OLD_FOLDS = (["解法"], ["解法", "變化題"])  # transitional: chapters without 思路 yet
FREE_FOLD = "思路"
LINK_CACHE: dict = {}
PRIORITY = re.compile(r"【(必考|常考|加分)】")
PART_HEADING = re.compile(r"^###\s+(.+?)\s*$")
SUMMARY_LINE = re.compile(r"^<summary>(.+)</summary>\s*$")
LABEL_LINE = re.compile(r"^\*\*[^*]+\*\*(（[^）]*）)?$")

# Runs one block: preload the solution module, then exec the block as main.py.
BOOT = r"""
import sys
root, module, path = sys.argv[1:4]
sys.path.insert(0, root)
ns = {"__name__": "__main__"}
if module:
    exec("from solutions." + module + " import *", ns)
with open(path, encoding="utf-8") as f:
    src = f.read()
try:
    exec(compile(src, "main.py", "exec"), ns)
except Exception as e:
    sys.stdout.flush()
    print(type(e).__name__ + (": " + str(e) if str(e) else ""))
    sys.exit(3)
"""


@dataclass
class Result:
    returncode: int
    output: str


@dataclass
class Block:
    start: int
    end: int
    code: str
    module: str
    marker: str | None = None
    arg: str = ""
    result: Result | None = None

    @property
    def runs(self) -> bool:
        return self.marker != "skip"


@dataclass
class Gen:
    start: int
    end: int
    expr: str
    module: str
    body: list[str]
    result: Result | None = None


@dataclass
class Section:
    start: int
    end: int


@dataclass
class Flush:
    line: int


@dataclass
class DetailsOpen:
    line: int


@dataclass
class DetailsClose:
    line: int


@dataclass
class Stats:
    ran: int = 0
    gens: int = 0
    skipped: list[str] = field(default_factory=list)


# --------------------------------------------------------------------------- running


def clean(text: str) -> str:
    lines = [ln.rstrip() for ln in text.splitlines()]
    while lines and not lines[-1]:
        lines.pop()
    return "\n".join(lines)


def env_with(seed: str) -> dict:
    return {
        "PATH": os.environ.get("PATH", ""),
        "HOME": os.environ.get("HOME", ""),
        "PYTHONHASHSEED": seed,
        "PYTHONIOENCODING": "utf-8",
        "PYTHONUTF8": "1",
        "PYTHONDONTWRITEBYTECODE": "1",
        "NO_COLOR": "1",
    }


def run_twice(cmd_for_seed) -> Result:
    results = []
    for seed in ("0", "1"):
        try:
            proc = subprocess.run(
                cmd_for_seed(), env=env_with(seed), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT, text=True, encoding="utf-8", timeout=30,
            )
            results.append(Result(proc.returncode, clean(proc.stdout)))
        except subprocess.TimeoutExpired:
            return Result(-2, "TIMEOUT after 30 s (mark an infinite loop with 'verify: skip ...')")
    if results[0] != results[1]:
        return Result(-1, "OUTPUT DEPENDS ON PYTHONHASHSEED (order of a set of strings?)\n" + results[0].output)
    return results[0]


def run_block(python: str, block: Block) -> Result:
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "main.py"
        path.write_text(block.code, encoding="utf-8")
        return run_twice(lambda: [python, "-c", BOOT, str(ROOT), block.module, str(path)])


def run_gen(python: str, gen: Gen) -> Result:
    return run_twice(lambda: [python, str(ROOT / "scripts" / "docgen.py"), gen.module or "-", gen.expr])


def render_output(output: str) -> list[str]:
    return [OUTPUT_BEGIN, "```text", *output.splitlines(), "```", OUTPUT_END]


# --------------------------------------------------------------------------- solutions


def top_level_defs(source: str) -> dict[str, str]:
    """name -> source text (decorators included) of top-level functions and classes."""
    lines = source.splitlines()
    defs = {}
    for node in ast.parse(source).body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            first = min([node.lineno] + [d.lineno for d in node.decorator_list])
            defs[node.name] = "\n".join(ln.rstrip() for ln in lines[first - 1 : node.end_lineno])
    return defs


class Solutions:
    def __init__(self) -> None:
        self.defs: dict[str, dict[str, str]] = {}
        self.shown: dict[str, set[str]] = {}

    def get(self, module: str) -> dict[str, str] | None:
        if module not in self.defs:
            path = ROOT / "solutions" / f"{module}.py"
            if not path.exists():
                return None
            self.defs[module] = top_level_defs(path.read_text(encoding="utf-8"))
            self.shown[module] = set()
        return self.defs[module]


def check_block_defs(block: Block, sols: Solutions, where: str, failures: list[str]) -> None:
    if not block.module:
        return
    defs = sols.get(block.module)
    try:
        mine = top_level_defs(block.code)
    except SyntaxError as e:
        failures.append(f"{where}: syntax error: {e}")
        return
    for name, text in mine.items():
        if name not in defs:
            continue
        if text != defs[name]:
            diff = difflib.unified_diff(defs[name].splitlines(), text.splitlines(),
                                        f"solutions/{block.module}.py", "document", lineterm="", n=1)
            failures.append(f"{where}: {name} differs from solutions/{block.module}.py:\n    " + "\n    ".join(diff))
        else:
            sols.shown[block.module].add(name)


# --------------------------------------------------------------------------- parsing


def find_marker(lines: list[str], fence: int) -> tuple[str | None, str]:
    k = fence - 1
    while k >= 0 and not lines[k].strip():
        k -= 1
    if k >= 0:
        m = MARKER.match(lines[k].strip())
        if m:
            return m.group(1), m.group(2)
    return None, ""


Event = Block | Gen | Section | Flush | DetailsOpen | DetailsClose


def parse(lines: list[str], rel: str, sols: Solutions, failures: list[str]) -> list[Event]:
    events: list[Event] = []
    module = ""
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        m = FENCE_OPEN.match(line)
        if m:
            ticks, lang = m.group(1), m.group(2).lower()
            j = i + 1
            while j < len(lines) and lines[j].rstrip() != ticks:
                j += 1
            if j >= len(lines):
                failures.append(f"{rel}:{i + 1}: unclosed code fence")
                break
            if lang == "python":
                marker, arg = find_marker(lines, i)
                if marker not in (None, "error", "skip"):
                    failures.append(f"{rel}:{i + 1}: unknown marker 'verify: {marker}'")
                if marker == "error" and not arg:
                    failures.append(f"{rel}:{i + 1}: 'verify: error' needs an exception name")
                code = "\n".join(lines[i + 1 : j]) + "\n"
                events.append(Block(i, j, code, module, marker, arg))
            i = j + 1
            continue
        h = HEADING.match(line)
        if h and len(h.group(1)) <= 2:
            module = ""
        sm = SOLUTION.match(stripped)
        if sm:
            module = sm.group(1)
            if sols.get(module) is None:
                failures.append(f"{rel}:{i + 1}: solutions/{module}.py does not exist")
                module = ""
        gm = GEN_OPEN.match(stripped)
        if gm:
            e = i + 1
            while e < len(lines) and lines[e].strip() != GEN_CLOSE:
                e += 1
            if e >= len(lines):
                failures.append(f"{rel}:{i + 1}: gen region is not closed with {GEN_CLOSE}")
                break
            events.append(Gen(i, e, gm.group(1), module, lines[i + 1 : e]))
            i = e + 1
            continue
        if MARKER.match(stripped):
            k = i + 1
            while k < len(lines) and not lines[k].strip():
                k += 1
            nxt = FENCE_OPEN.match(lines[k]) if k < len(lines) else None
            if not nxt or nxt.group(2).lower() != "python":
                failures.append(f"{rel}:{i + 1}: marker is not followed by a python block")
        if stripped == OUTPUT_BEGIN:
            e = i + 1
            while e < len(lines) and lines[e].strip() != OUTPUT_END:
                e += 1
            if e >= len(lines):
                failures.append(f"{rel}:{i + 1}: output section is not closed")
                break
            events.append(Section(i, e))
            i = e + 1
            continue
        if stripped.startswith("<details"):
            events.append(DetailsOpen(i))
        elif stripped == "</details>":
            events.append(DetailsClose(i))
        elif h or stripped == "---":
            events.append(Flush(i))
        i += 1
    events.append(Flush(len(lines)))
    return events


# --------------------------------------------------------------------------- format


def check_format(lines: list[str], rel: str, failures: list[str]) -> None:
    """Problem sections: priority tag, 題目 shown, then the 解法 and 變化題 folds with only labels, code and output."""
    ticks = ""
    fence_line = [False] * len(lines)
    for i, line in enumerate(lines):
        m = FENCE_OPEN.match(line)
        if ticks:
            fence_line[i] = True
            if line.rstrip() == ticks:
                ticks = ""
        elif m:
            fence_line[i] = True
            ticks = m.group(1)
    sections: list[tuple[int, int]] = []
    start = None
    for i, line in enumerate(lines + ["## end"]):
        if i < len(lines) and fence_line[i]:
            continue
        if line.startswith("## ") or line.startswith("# "):
            if start is not None:
                sections.append((start, i))
            start = i if line.startswith("## ") else None
    for s, e in sections:
        heads = [(i, PART_HEADING.match(lines[i]).group(1)) for i in range(s, e)
                 if not fence_line[i] and PART_HEADING.match(lines[i])]
        if "題目" not in [h for _, h in heads]:
            continue
        where = f"{rel}:{s + 1}"
        if not PRIORITY.search(lines[s]):
            failures.append(f"{where}: problem heading needs 【必考】, 【常考】 or 【加分】")
        names = [h for _, h in heads]
        if names == PARTS:
            folds = [SUMMARY_LINE.match(lines[i].strip()).group(1) for i in range(s, e)
                     if not fence_line[i] and SUMMARY_LINE.match(lines[i].strip())]
            if folds not in FOLDS and folds not in OLD_FOLDS:
                failures.append(f"{where}: after 題目 come the folds 思路, 解法 and, optionally, 變化題; found {folds}")
            body_start = next((i for i in range(heads[0][0], e) if not fence_line[i] and lines[i].strip() == "<details>"), e)
        else:
            failures.append(f"{where}: the only heading should be {PARTS}, found {names}")
            continue
        fold = None
        for i in range(body_start, e):
            text = lines[i].strip()
            if not fence_line[i] and SUMMARY_LINE.match(text):
                fold = SUMMARY_LINE.match(text).group(1)
            elif not fence_line[i] and text == "</details>":
                fold = None
            if fold == FREE_FOLD:
                continue
            if fence_line[i]:
                m = FENCE_OPEN.match(lines[i])
                if m and not (i == 0 or fence_line[i - 1]):
                    prev = next((lines[k].strip() for k in range(i - 1, s, -1) if lines[k].strip()), "")
                    if m.group(2).lower() != "python" and prev != OUTPUT_BEGIN:
                        failures.append(f"{rel}:{i + 1}: 解法 and 變化題 should only hold python blocks and their output")
                continue
            if (not text or LABEL_LINE.match(text) or text in (OUTPUT_BEGIN, OUTPUT_END, "<details>", "</details>", "---")
                    or MARKER.match(text) or SUMMARY_LINE.match(text)):
                continue
            failures.append(f"{rel}:{i + 1}: 解法 and 變化題 should only hold labels, code and output (no prose): {text[:40]}")


# --------------------------------------------------------------------------- links

LINK = re.compile(r"\]\(([^)\s]+)\)")


def slugify(heading: str) -> str:
    """GitHub's heading anchor: lowercase, drop punctuation, spaces become hyphens."""
    text = heading.strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def anchors_of(path: Path) -> set[str]:
    found: set[str] = set()
    counts: dict[str, int] = {}
    ticks = ""
    for line in path.read_text(encoding="utf-8").splitlines():
        m = FENCE_OPEN.match(line)
        if ticks:
            if line.rstrip() == ticks:
                ticks = ""
            continue
        if m:
            ticks = m.group(1)
            continue
        h = HEADING.match(line)
        if h:
            slug = slugify(line[len(h.group(0)):])
            n = counts.get(slug, 0)
            counts[slug] = n + 1
            found.add(slug if n == 0 else f"{slug}-{n}")
    return found


def check_links(path: Path, lines: list[str], rel: str, failures: list[str], cache: dict) -> None:
    ticks = ""
    for i, line in enumerate(lines):
        m = FENCE_OPEN.match(line)
        if ticks:
            if line.rstrip() == ticks:
                ticks = ""
            continue
        if m:
            ticks = m.group(1)
            continue
        for target in LINK.findall(line):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            file_part, _, anchor = target.partition("#")
            dest = (path.parent / file_part).resolve() if file_part else path
            if not dest.exists():
                failures.append(f"{rel}:{i + 1}: link to missing file {file_part}")
                continue
            if anchor and dest.suffix == ".md":
                if dest not in cache:
                    cache[dest] = anchors_of(dest)
                if anchor not in cache[dest]:
                    failures.append(f"{rel}:{i + 1}: link to missing heading #{anchor} in {dest.name}")


# --------------------------------------------------------------------------- checking


def check_result(block: Block, rel: str, failures: list[str]) -> None:
    res = block.result
    where = f"{rel}:{block.start + 1}"
    if res.returncode in (-1, -2):
        failures.append(f"{where}: {res.output.splitlines()[0]}")
    elif block.marker == "error":
        last = res.output.splitlines()[-1] if res.output else ""
        if res.returncode == 0:
            failures.append(f"{where}: marked 'verify: error {block.arg}' but ran without error")
        elif not last.startswith(block.arg):
            failures.append(f"{where}: expected {block.arg}, got: {last}")
    elif res.returncode != 0:
        last = res.output.splitlines()[-1] if res.output else f"exit code {res.returncode}"
        failures.append(f"{where}: unexpected error (mark it 'verify: error ...' if intended):\n    {last}")


def process_file(path: Path, python: str, update: bool, sols: Solutions, pool, stats: Stats) -> list[str]:
    rel = os.path.relpath(path, ROOT)
    lines = path.read_text(encoding="utf-8").splitlines()
    failures: list[str] = []
    events = parse(lines, rel, sols, failures)
    check_format(lines, rel, failures)
    check_links(path, lines, rel, failures, LINK_CACHE)

    blocks = [ev for ev in events if isinstance(ev, Block)]
    gens = [ev for ev in events if isinstance(ev, Gen)]
    for b in blocks:
        check_block_defs(b, sols, f"{rel}:{b.start + 1}", failures)
    runnable = [b for b in blocks if b.runs]
    for b, res in zip(runnable, pool.map(lambda b: run_block(python, b), runnable)):
        b.result = res
    for g, res in zip(gens, pool.map(lambda g: run_gen(python, g), gens)):
        g.result = res

    replace: dict[int, tuple[int, list[str]]] = {}
    insert: dict[int, list[str]] = {}
    by_end = {b.end: b for b in blocks}
    pending: list[Block] = []
    waiting: list[Block] | None = None
    answers: list[Section] = []

    def compare(b: Block, sec: Section) -> None:
        want = render_output(b.result.output)
        have = [ln.rstrip() for ln in lines[sec.start : sec.end + 1]]
        if have == want:
            return
        if update:
            replace[sec.start] = (sec.end, want)
        else:
            diff = difflib.unified_diff(have, want, "document", "actual", lineterm="", n=1)
            failures.append(f"{rel}:{b.start + 1}: output differs from the real result:\n    "
                            + "\n    ".join(list(diff)[:40]))

    def missing() -> None:
        for b in pending:
            if update:
                insert[b.end] = ["", *render_output(b.result.output)]
            else:
                failures.append(f"{rel}:{b.start + 1}: missing output section (run with --update)")
        pending.clear()

    def block_right_before(line: int) -> Block | None:
        k = line - 1
        while k >= 0 and not lines[k].strip():
            k -= 1
        return by_end.get(k)

    for ev in events:
        if isinstance(ev, Gen):
            stats.gens += 1
            res = ev.result
            where = f"{rel}:{ev.start + 1}"
            if res.returncode != 0:
                failures.append(f"{where}: gen failed:\n    " + "\n    ".join(res.output.splitlines()[-5:]))
                continue
            want = res.output.splitlines()
            have = [ln.rstrip() for ln in ev.body]
            while have and not have[0]:
                have.pop(0)
            while have and not have[-1]:
                have.pop()
            if have != want:
                if update and ev.end > ev.start + 1:
                    replace[ev.start + 1] = (ev.end - 1, ["", *want, ""])
                elif update:
                    insert[ev.start] = ["", *want, ""]
                else:
                    diff = difflib.unified_diff(have, want, "document", "actual", lineterm="", n=1)
                    failures.append(f"{where}: generated region differs:\n    " + "\n    ".join(list(diff)[:40]))
        elif isinstance(ev, Block):
            if not ev.runs:
                stats.skipped.append(f"{rel}:{ev.start + 1} ({ev.arg or 'no reason'})")
                continue
            check_result(ev, rel, failures)
            stats.ran += 1
            if ev.result.output:
                pending.append(ev)
        elif isinstance(ev, Section):
            b = block_right_before(ev.start)
            if b is not None and not b.runs:
                continue
            if b is not None:
                if b in pending:
                    pending.remove(b)
                    compare(b, ev)
                else:
                    failures.append(f"{rel}:{ev.start + 1}: output section after a block that prints nothing")
            elif waiting is not None:
                answers.append(ev)
            else:
                failures.append(f"{rel}:{ev.start + 1}: output section is not right after a block or in a <details>")
        elif isinstance(ev, DetailsOpen):
            if waiting is not None:
                failures.append(f"{rel}:{ev.line + 1}: nested <details> is not supported")
            waiting, answers = pending[:], []
            pending.clear()
        elif isinstance(ev, DetailsClose):
            missing()
            if waiting is None:
                failures.append(f"{rel}:{ev.line + 1}: </details> without <details>")
            elif len(answers) != len(waiting):
                failures.append(f"{rel}:{ev.line + 1}: <details> has {len(answers)} output section(s), "
                                f"but {len(waiting)} block(s) above it print something")
            else:
                for b, sec in zip(waiting, answers):
                    compare(b, sec)
            waiting = None
        else:
            missing()

    if update and (replace or insert):
        out: list[str] = []
        i = 0
        while i < len(lines):
            if i in replace:
                end, new = replace[i]
                out.extend(new)
                i = end + 1
                continue
            out.append(lines[i])
            if i in insert:
                out.extend(insert[i])
            i += 1
        path.write_text("\n".join(out) + "\n", encoding="utf-8")
        print(f"  updated {rel}")
    return failures


# --------------------------------------------------------------------------- repo checks


SIGNATURES = r"""
import importlib, inspect, json, sys
sys.path.insert(0, sys.argv[1])
out = {}
for name in sys.argv[2:]:
    sigs = {}
    for target in ("solutions", "practice"):
        try:
            mod = importlib.import_module(target + "." + name)
        except Exception as e:
            sigs[target] = "IMPORT ERROR: " + type(e).__name__ + ": " + str(e)
            continue
        sigs[target] = {k: str(inspect.signature(v)) for k, v in vars(mod).items()
                        if inspect.isfunction(v) and v.__module__ == mod.__name__ and not k.startswith("_")}
    out[name] = sigs
print(json.dumps(out))
"""


def check_repo(python: str) -> tuple[list[str], str]:
    import json

    failures: list[str] = []
    names = sorted(p.stem for p in (ROOT / "solutions").glob("ch*.py"))
    for name in names:
        if not (ROOT / "practice" / f"{name}.py").exists():
            failures.append(f"practice/{name}.py is missing")
        if not (ROOT / "tests" / f"test_{name}.py").exists():
            failures.append(f"tests/test_{name}.py is missing")
    for folder in ("practice", "tests"):
        for p in (ROOT / folder).glob("*.py"):
            stem = p.stem.removeprefix("test_")
            if stem.startswith("ch") and stem not in names:
                failures.append(f"{folder}/{p.name} has no matching solutions/{stem}.py")
    proc = subprocess.run([python, "-c", SIGNATURES, str(ROOT), *names], capture_output=True, text=True,
                          env=env_with("0"))
    if proc.returncode != 0:
        failures.append("could not read signatures:\n" + proc.stderr)
    else:
        for name, sigs in json.loads(proc.stdout).items():
            sol, pra = sigs.get("solutions"), sigs.get("practice")
            if isinstance(sol, str) or isinstance(pra, str):
                failures.append(f"{name}: {sol if isinstance(sol, str) else pra}")
            elif sol != pra:
                failures.append(f"practice/{name}.py functions {pra} do not match solutions {sol}")

    env = env_with("0") | {"TARGET": "solutions"}
    proc = subprocess.run([python, "-m", "unittest", "discover", "-s", "tests", "-t", "."], cwd=ROOT, env=env,
                          capture_output=True, text=True)
    summary = [ln for ln in proc.stderr.splitlines() if ln.startswith("Ran ")]
    status = proc.stderr.strip().splitlines()[-1] if proc.stderr.strip() else ""
    if proc.returncode != 0:
        failures.append("tests failed against solutions/:\n" + proc.stderr[-3000:])
    return failures, f"{summary[0] if summary else 'Ran 0 tests'}: {status}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="*", type=Path, help="markdown files (default: every .md in the repo root)")
    parser.add_argument("--update", action="store_true", help="rewrite output sections and gen regions")
    parser.add_argument("--python", default=sys.executable, help="interpreter that runs the code")
    parser.add_argument("--no-tests", action="store_true", help="skip the tests and practice checks")
    args = parser.parse_args()

    version = subprocess.run([args.python, "-c", "import sys; print('%d.%d.%d' % sys.version_info[:3])"],
                             capture_output=True, text=True, check=True).stdout.strip()
    print(f"Python {version}")
    if tuple(int(x) for x in version.split(".")[:2]) != EXPECTED_VERSION:
        print(f"  warning: the material was generated with Python {'.'.join(map(str, EXPECTED_VERSION))}; "
              "some error messages differ between versions")

    all_failures: list[str] = []
    if not args.no_tests:
        all_failures, test_line = check_repo(args.python)
        print(f"  {'FAIL' if all_failures else 'ok':4} tests and practice files — {test_line}")

    files = [f.resolve() for f in args.files] or sorted(ROOT.glob("*.md"))
    sols = Solutions()
    total = Stats()
    with ThreadPoolExecutor(max_workers=os.cpu_count() or 4) as pool:
        for path in files:
            stats = Stats()
            failures = process_file(path, args.python, args.update, sols, pool, stats)
            all_failures += failures
            total.ran += stats.ran
            total.gens += stats.gens
            total.skipped += stats.skipped
            print(f"  {'FAIL' if failures else 'ok':4} {os.path.relpath(path, ROOT)}: "
                  f"{stats.ran} blocks, {stats.gens} generated tables, {len(stats.skipped)} skipped")

    if not args.files:
        for p in sorted((ROOT / "solutions").glob("ch*.py")):
            defs = sols.get(p.stem)
            missing = [n for n in defs if not n.startswith("_") and n not in sols.shown.get(p.stem, set())]
            if missing:
                all_failures.append(f"solutions/{p.name}: never shown in the material: {', '.join(missing)}")

    print(f"Total: {total.ran} blocks ran, {total.gens} generated tables, {len(total.skipped)} skipped")
    for s in total.skipped:
        print(f"  skipped {s}")
    if all_failures:
        print(f"\n{len(all_failures)} failure(s):")
        for f in all_failures:
            print(f"  - {f}")
        return 1
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
