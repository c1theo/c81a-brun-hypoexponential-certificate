#!/usr/bin/env python3
"""
Strict AST, hygiene, independence, and zero-leak auditor for C_81a verifiers and bundle.
Checks:
  1. Zero float/complex literals in V1 and V2.
  2. Zero ast.Div ('/') nodes in V1 and V2.
  3. Zero assert statements in V1 and V2.
  4. Zero forbidden imports/calls (float, eval, exec, math, decimal, mpmath, numpy, scipy, sympy;
     plus fractions strictly forbidden in V2).
  5. Zero shared top-level function/class names outside main() between V1 and V2.
  6. LF-only (CR=0), zero em dashes (U+2014), zero en dashes (U+2013), zero IP/brand/path leaks
     across all authored files in the certificate bundle.
"""
from __future__ import annotations

import ast
import json
import pathlib
import sys


FORBIDDEN_IMPORTS_ALL = {
    "math", "cmath", "decimal", "mpmath", "numpy", "scipy", "sympy", "flint", "gmpy2",
}
FORBIDDEN_CALLS = {"float", "complex", "eval", "exec", "compile", "__import__"}
LEAK_SUBSTRINGS = (
    "bespokeworks", "opal", "girodev", "c:\\users", "/users/", "theoj", "hospitality",
)


def audit_python_file(path: pathlib.Path, forbid_fractions: bool) -> dict:
    raw = path.read_bytes()
    if b"\r" in raw:
        raise ValueError(f"CR byte found in {path.name}")
    src = raw.decode("utf-8")
    tree = ast.parse(src, filename=str(path))

    float_lits: list[int] = []
    div_nodes: list[int] = []
    assert_nodes: list[int] = []
    bad_imports: list[str] = []
    bad_calls: list[str] = []
    top_defs: set[str] = set()

    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            top_defs.add(node.name)

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            float_lits.append(getattr(node, "lineno", -1))
        elif isinstance(node, ast.Div):
            div_nodes.append(getattr(node, "lineno", -1))
        elif isinstance(node, ast.Assert):
            assert_nodes.append(getattr(node, "lineno", -1))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in FORBIDDEN_IMPORTS_ALL or (forbid_fractions and root == "fractions"):
                    bad_imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod in FORBIDDEN_IMPORTS_ALL or (forbid_fractions and mod == "fractions"):
                bad_imports.append(node.module or "")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_CALLS:
                bad_calls.append(f"{node.func.id}@L{getattr(node, 'lineno', -1)}")

    if float_lits:
        raise ValueError(f"{path.name}: float/complex literals at lines {float_lits}")
    if div_nodes:
        raise ValueError(f"{path.name}: ast.Div ('/') at lines {div_nodes}")
    if assert_nodes:
        raise ValueError(f"{path.name}: ast.Assert at lines {assert_nodes}")
    if bad_imports:
        raise ValueError(f"{path.name}: forbidden imports {bad_imports}")
    if bad_calls:
        raise ValueError(f"{path.name}: forbidden calls {bad_calls}")

    return {
        "file": path.name,
        "float_literals": 0,
        "ast_div_nodes": 0,
        "ast_assert_nodes": 0,
        "forbidden_imports": 0,
        "forbidden_calls": 0,
        "top_level_defs": sorted(top_defs),
    }


def audit_bundle_hygiene(root: pathlib.Path) -> dict:
    checked: list[str] = []
    for p in sorted(root.iterdir()):
        if not p.is_file():
            continue
        raw = p.read_bytes()
        if b"\r" in raw:
            raise ValueError(f"CR (0x0D) found in {p.name}")
        txt = raw.decode("utf-8")
        if "\u2014" in txt:
            raise ValueError(f"em dash (U+2014) found in {p.name}")
        if "\u2013" in txt:
            raise ValueError(f"en dash (U+2013) found in {p.name}")
        low = txt.lower()
        for tok in LEAK_SUBSTRINGS:
            if tok in low and p.name != "audit_verifiers_ast.py":
                raise ValueError(f"leak substring {tok!r} found in {p.name}")
        checked.append(p.name)
    return {"files_checked": len(checked), "cr_bytes": 0, "em_dashes": 0, "en_dashes": 0, "leaks": 0}


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent
    r1 = audit_python_file(root.joinpath("verify_c81a_v1.py"), forbid_fractions=False)
    r2 = audit_python_file(root.joinpath("verify_c81a_v2.py"), forbid_fractions=True)

    shared = (set(r1["top_level_defs"]) & set(r2["top_level_defs"])) - {"main"}
    if shared:
        raise ValueError(f"V1 and V2 share top-level definitions outside main: {sorted(shared)}")

    hyg = audit_bundle_hygiene(root)
    print(json.dumps({
        "status": "AST_AUDIT_PASS",
        "V1": r1,
        "V2": r2,
        "shared_defs_outside_main": sorted(shared),
        "hygiene": hyg,
    }, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
