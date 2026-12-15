"""Static equivalence check between the executed notebook and its documented edition.

Usage:
    python scripts/verify_notebook_equivalence.py ORIGINAL.ipynb DOCUMENTED.ipynb [report.json]

Checks
  1. Both notebooks are valid against the Jupyter notebook schema (nbformat).
  2. Same number and order of code cells.
  3. Every code cell parses (IPython magics such as %pip are translated first) and its abstract
     syntax tree is identical to the original's once docstrings are set aside. Comments never
     reach the AST, so added comments cannot change behaviour.
  4. Stored outputs and execution counts are byte-identical.
  5. Colab form lines (#@title / #@param) are unchanged.
  6. Original Markdown cells are all present, in order; any whose text changed are listed.
  7. No credential-like strings appear in sources or outputs.
This is a static check: it does not execute the notebook.
"""
import ast
import json
import re
import sys

import nbformat
from IPython.core.inputtransformer2 import TransformerManager

orig_path, new_path = sys.argv[1], sys.argv[2]
report_path = sys.argv[3] if len(sys.argv) > 3 else None
TM = TransformerManager()


def load(p):
    nb = nbformat.read(p, as_version=4)
    nbformat.validate(nb)                       # raises if the schema is violated
    return nb


def strip_docstrings(tree):
    """Remove leading string-constant statements (docstrings) from modules, functions and classes."""
    docs = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            body = node.body
            if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) \
                    and isinstance(body[0].value.value, str):
                docs.append(getattr(node, "name", "<module>"))
                node.body = body[1:] or [ast.Pass()]
    return tree, docs


def canon(source):
    code = TM.transform_cell(source)            # %pip ... -> get_ipython().run_line_magic(...)
    tree = ast.parse(code)
    tree, docs = strip_docstrings(tree)
    return ast.dump(tree, include_attributes=False), docs


A, B = load(orig_path), load(new_path)
ca = [c for c in A.cells if c.cell_type == "code"]
cb = [c for c in B.cells if c.cell_type == "code"]
rep = {"original": orig_path, "documented": new_path, "schema_valid": True,
       "code_cells": [len(ca), len(cb)], "cells": [len(A.cells), len(B.cells)], "per_cell": [], "problems": []}
if len(ca) != len(cb):
    rep["problems"].append("different number of code cells")

for k, (x, y) in enumerate(zip(ca, cb)):
    dx, docs_x = canon(x.source)
    dy, docs_y = canon(y.source)
    first = x.source.splitlines()[0] if x.source else ""
    forms_x = [l.strip() for l in x.source.splitlines() if "#@" in l]
    forms_y = [l.strip() for l in y.source.splitlines() if "#@" in l]
    com_x = sum(1 for l in x.source.splitlines() if l.strip().startswith("#"))
    com_y = sum(1 for l in y.source.splitlines() if l.strip().startswith("#"))
    row = {"code_cell": k + 1, "label": first[:90], "execution_count": x.execution_count,
           "ast_identical_ignoring_docstrings": dx == dy,
           "docstrings_added": sorted(set(docs_y) - set(docs_x)),
           "comment_lines_added": com_y - com_x,
           "outputs_identical": json.dumps(x.get("outputs", []), sort_keys=True) == json.dumps(y.get("outputs", []), sort_keys=True),
           "execution_count_identical": x.execution_count == y.execution_count,
           "colab_form_lines_identical": forms_x == forms_y}
    rep["per_cell"].append(row)
    for key in ["ast_identical_ignoring_docstrings", "outputs_identical", "execution_count_identical", "colab_form_lines_identical"]:
        if not row[key]:
            rep["problems"].append(f"code cell {k + 1}: {key} is False")

# Markdown: every original Markdown cell must still be present, in order (matched by cell id)
ma = [c for c in A.cells if c.cell_type == "markdown"]
idx_b = {c.get("id"): c for c in B.cells}
changed, missing = [], []
for c in ma:
    d = idx_b.get(c.get("id"))
    if d is None:
        missing.append(c.get("id"))
    elif d.source != c.source:
        changed.append({"id": c.get("id"), "first_line": c.source.splitlines()[0][:80]})
order_a = [c.get("id") for c in A.cells]
order_b = [c.get("id") for c in B.cells if c.get("id") in set(order_a)]
rep["markdown"] = {"original_markdown_cells": len(ma), "missing": missing, "text_changed": changed,
                   "added_markdown_cells": len([c for c in B.cells if c.get("id") not in set(order_a)]),
                   "original_cell_order_preserved": order_a == order_b}
if missing or order_a != order_b:
    rep["problems"].append("original cells missing or reordered")

# Credentials scan (sources and outputs)
pat = re.compile(r"(sk-[A-Za-z0-9]{16,}|hf_[A-Za-z0-9]{16,}|AIza[0-9A-Za-z_\-]{20,}|ghp_[A-Za-z0-9]{20,}|"
                 r"api[_-]?key\s*=\s*['\"][^'\"]+|password\s*=\s*['\"][^'\"]+)", re.I)
hits = []
for c in B.cells:
    blob = c.source + json.dumps(c.get("outputs", []))
    hits += [m.group(0)[:30] for m in pat.finditer(blob)]
rep["credential_like_strings"] = hits
if hits:
    rep["problems"].append("credential-like strings found")

ok = not rep["problems"]
rep["result"] = "PASS" if ok else "FAIL"
print(f"Schema valid: yes | code cells {len(ca)} -> {len(cb)} | all cells {len(A.cells)} -> {len(B.cells)}")
print(f"AST identical (ignoring docstrings): {sum(r['ast_identical_ignoring_docstrings'] for r in rep['per_cell'])}/{len(cb)}")
print(f"Outputs identical: {sum(r['outputs_identical'] for r in rep['per_cell'])}/{len(cb)}; "
      f"execution counts identical: {sum(r['execution_count_identical'] for r in rep['per_cell'])}/{len(cb)}")
print(f"Docstrings added: {sum(len(r['docstrings_added']) for r in rep['per_cell'])}; "
      f"comment lines added: {sum(r['comment_lines_added'] for r in rep['per_cell'])}")
print(f"Markdown: {len(changed)} original cell(s) edited, {rep['markdown']['added_markdown_cells']} added, "
      f"order preserved: {rep['markdown']['original_cell_order_preserved']}")
print(f"Credential-like strings: {len(hits)}")
print("RESULT:", rep["result"], *rep["problems"], sep="\n  ")
if report_path:
    json.dump(rep, open(report_path, "w"), indent=2)
sys.exit(0 if ok else 1)
