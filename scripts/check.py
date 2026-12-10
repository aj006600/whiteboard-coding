#!/usr/bin/env python3
"""Run the tests of one problem, or a whole chapter, against your practice/ files.

    python3 scripts/check.py ch02_01              # practice/ch02_01_*.py
    python3 scripts/check.py ch02                 # every problem in chapter 2
    python3 scripts/check.py                      # every problem
    python3 scripts/check.py --solutions ch02_01  # the reference solutions instead
"""

import argparse
import os
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("prefix", nargs="?", default="", help="for example ch02_01 or ch02")
    parser.add_argument("--solutions", action="store_true", help="test solutions/ instead of practice/")
    args = parser.parse_args()

    target = "solutions" if args.solutions else "practice"
    os.environ["TARGET"] = target  # tests/support.py reads it when the tests are imported
    sys.path.insert(0, str(ROOT))
    sys.dont_write_bytecode = True

    names = sorted(p.stem for p in (ROOT / "tests").glob(f"test_{args.prefix}*.py"))
    if not names:
        print(f"找不到 tests/test_{args.prefix}*.py，題號的寫法像 ch02_01 或 ch02")
        return 2
    print(f"測試 {target}/：{', '.join(n.removeprefix('test_') for n in names)}\n", flush=True)
    suite = unittest.defaultTestLoader.loadTestsFromNames([f"tests.{n}" for n in names])
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    sys.stderr.flush()
    if result.wasSuccessful():
        print("\n全部通過 ✅")
        return 0
    failed = {}
    for test, _ in result.failures + result.errors:
        params = getattr(test, "params", {})
        key = params.get("func") or test.id().split(".")[-1]
        failed[key] = failed.get(key, 0) + 1
    print("\n還沒通過（看上面的 FAIL / ERROR 訊息）❌")
    for key, count in failed.items():
        print(f"  {key}：{count} 個案例")
    return 1


if __name__ == "__main__":
    sys.exit(main())
