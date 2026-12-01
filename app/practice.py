"""Practice exercises are Markdown files in a topic's practice/ folder (topics/<topic>/practice/),
one exercise per file. Drop a new file in to add an exercise. Files are listed in filename order,
so prefix them with a number (e.g. 36-my-exercise.md). Exercise ids must be unique across all
topics, because saved progress is keyed by the id.

File format:

    ---
    id: two-sum                 # URL-safe and unique
    title: Two Sum
    topic: Dictionaries         # group heading on the topic's Practice page
    difficulty: easy            # easy | medium | hard
    lesson: 9                   # optional: number of the lesson section it practices
    ---

    ## Prompt
    Markdown: what to build. `inline code`, **bold**, fenced code and "- " bullet lists work.

    ## Starter
    ```python
    def two_sum(nums, target):
        pass
    ```

    ## Examples            (optional) shown to the learner; each `assert` is one test
    ```python
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    ```

    ## Tests               hidden tests, run on Submit after the examples
    ```python
    assert two_sum([3, 3], 6) == [0, 1]
    ```

    ## Hints               (optional) one "- " bullet per hint, revealed one at a time
    - Hint one.
    - Hint two.

    ## Solution
    ```python
    def two_sum(nums, target): ...
    ```

    ## Explanation         (optional) Markdown shown with the solution

Add `layout: cells` to the front matter to show the exercise as a notebook with one cell per
top-level function of the starter. A `# ---------- name ----------` comment in the starter starts
a group heading, and the comment on a `def` line becomes that cell's task. Each assert in
Examples and Tests is a check of the first cell function it names; a trailing `# note` on an
assert is shown with its result. The starter's other top-level lines and the non-assert lines
of Examples and Tests are hidden setup that runs before every cell.
"""
import os
import re
from collections import OrderedDict

from flask import current_app

ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
DIFFICULTIES = ("easy", "medium", "hard")
SECTION_RE = re.compile(r"^##[ \t]+(.+?)[ \t]*$", re.M)
CODE_RE = re.compile(r"```[\w+-]*[ \t]*\n(.*?)^```", re.S | re.M)
REQUIRED_SECTIONS = ("prompt", "starter", "tests", "solution")


def parse_exercise(text, name="exercise"):
    text = text.replace("\r\n", "\n")
    meta = {}
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end == -1:
            raise ValueError(f"{name}: front matter is not closed with ---")
        for line in text[4:end].splitlines():
            line = line.split(" #", 1)[0].strip()
            if line:
                key, _, value = line.partition(":")
                meta[key.strip().lower()] = value.strip()
        text = text[end + 4:]
    sections = {}
    matches = list(SECTION_RE.finditer(text))
    for i, m in enumerate(matches):
        body_end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        sections[m.group(1).strip().lower()] = text[m.end():body_end].strip("\n")

    for field in ("id", "title", "topic", "difficulty"):
        if not meta.get(field):
            raise ValueError(f"{name}: missing '{field}' in front matter")
    if not ID_RE.match(meta["id"]):
        raise ValueError(f"{name}: id must be lowercase letters, digits and dashes")
    if meta["difficulty"] not in DIFFICULTIES:
        raise ValueError(f"{name}: difficulty must be one of {', '.join(DIFFICULTIES)}")
    for s in REQUIRED_SECTIONS:
        if s not in sections:
            raise ValueError(f"{name}: missing '## {s.title()}' section")

    def code(section, required=True):
        body = sections.get(section, "")
        m = CODE_RE.search(body)
        if not m:
            if required:
                raise ValueError(f"{name}: '## {section.title()}' needs a ```python code block")
            return ""
        return m.group(1).rstrip() + "\n"

    hints = []
    for line in sections.get("hints", "").splitlines():
        if line.startswith("- "):
            hints.append(line[2:].strip())
        elif line.strip() and hints:
            hints[-1] += " " + line.strip()

    examples = code("examples", required=False)
    tests = code("tests")
    ex = {
        "hidden_count": _count_asserts(tests),
        "example_count": _count_asserts(examples),
        "try_snippet": _try_snippet(examples),
        "id": meta["id"],
        "title": meta["title"],
        "topic": meta["topic"],
        "difficulty": meta["difficulty"],
        "lesson": int(meta["lesson"]) if meta.get("lesson", "").isdigit() else None,
        "prompt": sections["prompt"].strip(),
        "starter": code("starter"),
        "examples": examples,
        "tests": tests,
        "hints": hints,
        "solution": code("solution"),
        "explanation": sections.get("explanation", "").strip(),
        "layout": meta.get("layout", "single"),
    }
    if ex["layout"] == "cells":
        ex["cells"], ex["setup"] = _build_cells(ex, name)
    return ex


GROUP_RE = re.compile(r"^#\s*-{2,}\s*(.+?)\s*-{2,}\s*$")
DEF_RE = re.compile(r"^def\s+([A-Za-z_]\w*)\s*\(")
MARK_RE = re.compile(r"^# %%\s*([A-Za-z_]\w*)\s*$")


def _strip_def_comment(line):
    """`def f(x):     # do this` -> ("def f(x):", "do this")."""
    m = re.match(r"^(def\s.*?:)\s*#\s*(.*)$", line)
    return (m.group(1), m.group(2).strip()) if m else (line.rstrip(), "")


def split_functions(code):
    """Top-level functions in `code` as an OrderedDict name -> source.

    Code saved by the notebook page marks each cell with a `# %% name` line; everything up to the
    next marker is that cell, even extra helper lines. Plain code is split at top-level `def`
    lines instead, and a function ends at the next line that is not indented.
    """
    lines = (code or "").replace("\r\n", "\n").split("\n")
    out, cur = OrderedDict(), None
    if any(MARK_RE.match(line) for line in lines):
        for line in lines:
            m = MARK_RE.match(line)
            if m:
                cur = m.group(1)
                out[cur] = []
            elif cur:
                out[cur].append(line)
    else:
        for line in lines:
            m = DEF_RE.match(line)
            if m:
                cur = m.group(1)
                out[cur] = [line]
            elif cur and (not line or line[0] in " \t"):
                out[cur].append(line)
            else:
                cur = None
    return OrderedDict((k, "\n".join(v).strip("\n") + "\n") for k, v in out.items())


def cell_code(source):
    """A function's source with the task comment taken off its def line."""
    first, _, rest = source.partition("\n")
    return _strip_def_comment(first)[0] + ("\n" + rest if rest else "\n")


def _build_cells(ex, name):
    import ast
    starter_fns = split_functions(ex["starter"])
    solution_fns = split_functions(ex["solution"])
    if not starter_fns:
        raise ValueError(f"{name}: layout: cells needs top-level functions in the starter")
    group, groups = "", {}
    for line in ex["starter"].splitlines():
        m = GROUP_RE.match(line)
        if m:
            group = m.group(1)
        d = DEF_RE.match(line)
        if d:
            groups[d.group(1)] = group
    cells = OrderedDict()
    for n, src in starter_fns.items():
        if n not in solution_fns:
            raise ValueError(f"{name}: solution has no function {n}")
        header, task = _strip_def_comment(src.split("\n", 1)[0])
        cells[n] = {
            "name": n, "group": groups.get(n, ""), "task": task, "signature": header[4:-1],
            "starter": cell_code(src), "solution": cell_code(solution_fns[n]), "checks": [],
        }
    setup = []
    for stmt in ast.parse(ex["starter"]).body:
        if not isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef)):
            setup.append(ast.get_source_segment(ex["starter"], stmt))
    for kind, source in (("example", ex["examples"]), ("hidden", ex["tests"])):
        src_lines = source.splitlines()
        for stmt in ast.parse(source).body:
            seg = ast.get_source_segment(source, stmt)
            if not isinstance(stmt, ast.Assert):
                if seg not in setup:
                    setup.append(seg)
                continue
            used = sorted((x.lineno, x.col_offset, x.id) for x in ast.walk(stmt)
                          if isinstance(x, ast.Name) and x.id in cells)
            if not used:
                raise ValueError(f"{name}: check names no cell function: {seg}")
            tail = src_lines[stmt.end_lineno - 1][stmt.end_col_offset:]
            note = tail.split("#", 1)[1].strip() if "#" in tail else ""
            cells[used[0][2]]["checks"].append({"src": seg, "note": note, "hidden": kind == "hidden"})
    for c in cells.values():
        if not c["checks"]:
            raise ValueError(f"{name}: function {c['name']} has no checks")
    return list(cells.values()), "\n\n".join(setup) + "\n"


def _count_asserts(source):
    import ast
    try:
        return sum(1 for s in ast.parse(source).body if isinstance(s, ast.Assert))
    except SyntaxError:
        return 0


def _try_snippet(examples):
    """The call from the first `assert call == expected` example, to prefill the scratch cell."""
    import ast
    try:
        for stmt in ast.parse(examples).body:
            t = getattr(stmt, "test", None)
            if isinstance(stmt, ast.Assert) and isinstance(t, ast.Compare) and isinstance(t.left, ast.Call):
                return ast.get_source_segment(examples, t.left)
    except SyntaxError:
        pass
    return ""


def load_exercises(directory):
    found = OrderedDict()
    if not os.path.isdir(directory):
        return found
    for name in sorted(os.listdir(directory)):
        if not name.endswith(".md") or name.lower() == "readme.md":
            continue
        with open(os.path.join(directory, name), encoding="utf-8") as f:
            ex = parse_exercise(f.read(), name)
        if ex["id"] in found:
            raise ValueError(f"{name}: duplicate exercise id '{ex['id']}'")
        ex["number"] = len(found) + 1
        found[ex["id"]] = ex
    return found


def all_exercises():
    return current_app.extensions["practice"]


def get_exercise(exercise_id):
    return all_exercises().get(exercise_id)


def group(exercises):
    """Exercises grouped by their `topic` front matter, in file order."""
    grouped = OrderedDict()
    for ex in exercises:
        grouped.setdefault(ex["topic"], []).append(ex)
    return grouped
