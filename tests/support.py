"""Shared test helpers.

TARGET (environment variable) picks the folder the tests import from:
solutions (default) or practice. scripts/check.py sets it for you.
"""

import contextlib
import importlib
import io
import os
import unittest

TARGET = os.environ.get("TARGET", "solutions")


def load(name):
    """Import solutions.<name> or practice.<name>, depending on TARGET."""
    return importlib.import_module(f"{TARGET}.{name}")


def printed(func, *args):
    """Run func(*args) and return everything it printed."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        func(*args)
    return buf.getvalue()


def visible(text):
    """Show spaces as · and line breaks as ↵ so differences in whitespace are visible."""
    if not text:
        return "（沒有印出任何東西）"
    return text.replace(" ", "·").replace("\n", "↵\n")


class PrintCase(unittest.TestCase):
    def assertPrints(self, func, args, expected):
        got = printed(func, *args)
        if got != expected:
            call = f"{func.__name__}({', '.join(repr(a) for a in args)})"
            self.fail(
                f"\n{call} 印出來的和預期不同（· 是空格、↵ 是換行）\n"
                f"--- 預期\n{visible(expected)}\n--- 實際\n{visible(got)}"
            )


def linked(module, values):
    """Build a linked list with module.ListNode, without relying on the code under test."""
    head = None
    for v in reversed(values):
        head = module.ListNode(v, head)
    return head


def values_of(head, limit=100):
    """Walk a linked list into a Python list; stop after `limit` nodes so a cycle cannot hang a test."""
    out = []
    while head and len(out) < limit:
        out.append(head.val)
        head = head.next
    return out
