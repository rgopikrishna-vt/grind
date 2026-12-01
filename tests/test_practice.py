import json
import os
import re

import pytest

import importlib.util

from app.practice import load_exercises, parse_exercise

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# The same runner the browser loads into Pyodide, imported here with CPython.
_spec = importlib.util.spec_from_file_location("grind_runner", os.path.join(ROOT, "app", "static", "practice", "runner.py"))
runner = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(runner)
EXERCISES = load_exercises(os.path.join(ROOT, "topics", "python-basics", "practice"))
N = len(EXERCISES)
PRACTICE = "/topics/python-basics/practice"

from test_app import app, client, csrf, register  # noqa: E402,F401  (shared fixtures)


def groups(ex):
    return [("example", ex["examples"]), ("hidden", ex["tests"])]


def test_starter_set_loaded():
    assert len(EXERCISES) >= 30
    for ex in EXERCISES.values():
        assert ex["hints"], f"{ex['id']} has no hints"
        assert ex["hidden_count"] >= 3, f"{ex['id']} needs at least 3 hidden tests"


@pytest.mark.parametrize("ex_id", list(EXERCISES))
def test_solution_passes_its_tests(ex_id):
    ex = EXERCISES[ex_id]
    res = runner.grade(ex["solution"], groups(ex))
    assert res["error"] is None, res["error"]
    failed = [r for r in res["results"] if not r["ok"]]
    assert not failed, failed
    assert res["total"] == ex["example_count"] + ex["hidden_count"]


@pytest.mark.parametrize("ex_id", list(EXERCISES))
def test_starter_does_not_pass(ex_id):
    ex = EXERCISES[ex_id]
    res = runner.grade(ex["starter"], groups(ex))
    assert res["error"] is not None or res["passed"] < res["total"]


def test_grade_reports_got_and_expected():
    res = runner.grade("def f(x):\n    return x + 1\n", [("hidden", "assert f(1) == 2\nassert f(2) == 5\n")])
    assert [r["ok"] for r in res["results"]] == [True, False]
    assert res["results"][1]["got"] == "3" and res["results"][1]["expected"] == "5"


def test_grade_reports_errors():
    res = runner.grade("def f(:\n", [("hidden", "assert f() == 1")])
    assert "SyntaxError" in res["error"]
    res = runner.grade("def f():\n    return 1 / 0\n", [("hidden", "assert f() == 1")])
    assert "ZeroDivisionError" in res["results"][0]["message"]
    assert "grind_runner" not in res["results"][0]["message"] and "runner.py" not in res["results"][0]["message"]


def test_run_cell_keeps_state_and_shows_last_value():
    out = []
    emit = lambda kind, text: out.append((kind, text))
    runner.reset("t")
    assert runner.run_cell("x = 20\nprint('hi')", "t", emit=emit) == {"result": None, "error": None}
    assert out == [("stdout", "hi"), ("stdout", "\n")]
    assert runner.run_cell("x * 2 + 2", "t")["result"] == "42"
    assert runner.run_cell("x", "other")["error"].endswith("NameError: name 'x' is not defined")


def test_run_cell_reads_stdin():
    out = []
    r = runner.run_cell("name = input('Name? ')\nprint('Hi', name)", "s", stdin="Ana\n", emit=lambda k, t: out.append(t))
    assert r["error"] is None
    assert "".join(out) == "Name? Hi Ana\n"
    r = runner.run_cell("input()", "s")
    assert "EOFError" in r["error"] and "stdin box" in r["error"]


def test_parse_rejects_bad_files():
    with pytest.raises(ValueError, match="missing 'difficulty'"):
        parse_exercise("---\nid: x\ntitle: X\ntopic: T\n---\n## Prompt\nhi\n")
    with pytest.raises(ValueError, match="Solution"):
        parse_exercise("---\nid: x\ntitle: X\ntopic: T\ndifficulty: easy\n---\n## Prompt\nhi\n## Starter\n```python\npass\n```\n## Tests\n```python\nassert 1\n```\n")


# ---------- web ----------

def _json_post(client, url, token, body):
    return client.post(url, data=json.dumps(body), headers={"X-CSRF-Token": token, "Content-Type": "application/json"})


def test_practice_pages_require_login(client):
    assert client.get("/practice").status_code == 302
    assert client.get("/scratchpad").status_code == 302


def test_practice_progress_flow(client):
    register(client)
    assert client.get("/practice").headers["Location"].endswith("/topics/python-basics/practice")
    html = client.get(PRACTICE).get_data(as_text=True)
    assert f"0 of {N} solved" in html and "Two Sum" in html
    page = client.get("/practice/two-sum").get_data(as_text=True)
    assert "def two_sum(nums, target):" in page
    assert "seen = {}" not in page, "the solution must not be sent before it is asked for"
    token = csrf(client, PRACTICE)

    assert _json_post(client, "/practice/two-sum/save", token, {"code": "my draft", "hints_used": 2}).get_json()["ok"]
    assert "my draft" in client.get("/practice/two-sum").get_data(as_text=True)

    r = _json_post(client, "/practice/two-sum/submit", token, {"code": "attempt 1", "passed": False}).get_json()
    assert r == {"ok": True, "solved": False, "first_solve": False, "attempts": 1}
    r = _json_post(client, "/practice/two-sum/submit", token, {"code": "attempt 2", "passed": True}).get_json()
    assert r["solved"] and r["first_solve"] and r["attempts"] == 2
    r = _json_post(client, "/practice/two-sum/submit", token, {"code": "attempt 3", "passed": False}).get_json()
    assert r["solved"] and not r["first_solve"], "solved stays solved"
    assert f"1 of {N} solved" in client.get(PRACTICE).get_data(as_text=True)
    assert f"1/{N} exercises solved" in client.get("/").get_data(as_text=True)

    sol = _json_post(client, "/practice/two-sum/solution", token, {}).get_json()
    assert "seen = {}" in sol["solution"] and "<p>" in sol["explanation_html"]


def test_practice_rejects_bad_input(client):
    register(client)
    token = csrf(client, PRACTICE)
    assert client.get("/practice/nope").status_code == 404
    assert _json_post(client, "/practice/two-sum/save", token, {"code": 5}).status_code == 400
    assert _json_post(client, "/practice/two-sum/save", token, {"code": "x" * 200_000}).status_code == 400
    assert client.post("/practice/two-sum/save", json={"code": "x"}).status_code == 400  # no CSRF token


def test_progress_is_per_user(client, app):
    register(client, "alice")
    token = csrf(client, PRACTICE)
    _json_post(client, "/practice/fizzbuzz/submit", token, {"code": "alice code", "passed": True})
    other = app.test_client()
    register(other, "bob")
    assert f"0 of {N} solved" in other.get(PRACTICE).get_data(as_text=True)
    assert "alice code" not in other.get("/practice/fizzbuzz").get_data(as_text=True)


def test_scratchpad_notebooks(client, app):
    register(client)
    token = csrf(client, "/scratchpad")
    r = client.post("/scratchpad/new", data={"csrf_token": token})
    nb_url = r.headers["Location"]
    nb_id = int(nb_url.rstrip("/").split("/")[-1])
    page = client.get(nb_url).get_data(as_text=True)
    assert "Scratchpad" in page and "Counter" in page  # welcome cells on the first notebook

    cells = [{"type": "markdown", "source": "# Notes"}, {"type": "code", "source": "print(input())", "stdin": "hi"}]
    ok = _json_post(client, f"/scratchpad/{nb_id}/save", token, {"title": "  Graphs  ", "cells": cells})
    assert ok.get_json()["ok"]
    listing = client.get("/scratchpad").get_data(as_text=True)
    assert "Graphs" in listing
    page = client.get(nb_url).get_data(as_text=True)
    assert re.search(r'"stdin":\s*"hi"', page)

    assert _json_post(client, f"/scratchpad/{nb_id}/save", token, {"title": "x", "cells": [{"type": "bogus"}]}).status_code == 400
    assert _json_post(client, f"/scratchpad/{nb_id}/save", token, {"title": "", "cells": []}).status_code == 400

    other = app.test_client()
    register(other, "mallory")
    assert other.get(nb_url).status_code == 404
    t2 = csrf(other, "/scratchpad")
    assert _json_post(other, f"/scratchpad/{nb_id}/save", t2, {"title": "pwn", "cells": []}).status_code == 404

    second = client.post("/scratchpad/new", data={"csrf_token": token}).headers["Location"]
    assert "Counter" not in client.get(second).get_data(as_text=True)  # later notebooks start empty

    r = client.post(f"/scratchpad/{nb_id}/delete", data={"csrf_token": token})
    assert r.status_code == 302
    assert client.get(nb_url).status_code == 404


DRILLS = load_exercises(os.path.join(ROOT, "topics", "python-basics", "drills"))
CELL_EXERCISES = {**{k: v for k, v in EXERCISES.items() if v["layout"] == "cells"}, **DRILLS}


@pytest.mark.parametrize("ex_id", list(CELL_EXERCISES))
def test_cell_answers_pass_and_starters_fail(ex_id):
    ex = CELL_EXERCISES[ex_id]
    for c in ex["cells"]:
        srcs = [k["src"] for k in c["checks"]]
        res = runner.check_cell(ex["setup"], c["solution"], srcs)
        assert res["error"] is None and res["passed"] == res["total"], (c["name"], res)
        res = runner.check_cell(ex["setup"], c["starter"], srcs)
        assert res["error"] is not None or res["passed"] < res["total"], c["name"]


def test_check_cell_shows_what_the_function_returned():
    setup = "def after(fn, obj, *args):\n    fn(obj, *args)\n    return obj\n"
    res = runner.check_cell(setup, "def get(lst, i):\n    return lst[i]\n",
                            ["assert get([10, 20], 1) == 20", "assert get([10, 20], 5) == 1"])
    ok, err = res["checks"]
    assert ok == {"call": "get([10, 20], 1)", "inplace": False, "ok": True, "got": "20", "expected": "20", "message": None}
    assert not err["ok"] and err["message"] == "IndexError: list index out of range"
    res = runner.check_cell(setup, "def add(lst, x):\n    lst.append(x)\n", ["assert after(add, [1], 2) == [1, 2]"])
    assert res["checks"][0]["call"] == "add([1], 2)" and res["checks"][0]["inplace"] and res["checks"][0]["got"] == "[1, 2]"
    res = runner.check_cell("", "def has(xs, x):\n    return xs.count(x)\n", ["assert has([1], 1) == True"])
    assert not res["checks"][0]["ok"], "1 is not the answer when True is expected"
    res = runner.check_cell("", "def f(:\n", ["assert f() == 1"])
    assert "SyntaxError" in res["error"]


def test_split_functions_reads_saved_cells_and_plain_code():
    from app.practice import cell_code, split_functions
    plain = "from x import y\n\n# --- a ---\ndef a():    # task\n    return 1\ndef b(n):\n\n    return n\nprint(1)\n"
    got = split_functions(plain)
    assert list(got) == ["a", "b"] and got["b"] == "def b(n):\n\n    return n\n"
    assert cell_code(got["a"]) == "def a():\n    return 1\n"
    saved = "# %% a\nHELPER = 2\ndef a():\n    return HELPER\n\n# %% b\ndef b(n):\n    return n\n"
    got = split_functions(saved)
    assert got["a"] == "HELPER = 2\ndef a():\n    return HELPER\n"


def test_drill_page_shows_one_cell_per_function(client):
    register(client)
    ex = EXERCISES["operations-drill"]
    page = client.get("/practice/operations-drill").get_data(as_text=True)
    assert page.count('class="cell drill-cell"') == len(ex["cells"])
    assert "return lst.pop()" not in page, "answers must not be sent before they are asked for"
    token = csrf(client, PRACTICE)
    # Answers saved in the old one-editor format still land in their cells.
    old = ex["starter"].replace("def list_get(lst, i):             # return the item at index i\n    pass",
                                "def list_get(lst, i):             # return the item at index i\n    return lst[i]")
    _json_post(client, "/practice/operations-drill/save", token, {"code": old})
    page = client.get("/practice/operations-drill").get_data(as_text=True)
    assert "def list_get(lst, i):\n    return lst[i]</textarea>" in page
    sol = _json_post(client, "/practice/operations-drill/solution", token, {}).get_json()
    assert sol["cells"]["list_pop_last"] == "def list_pop_last(lst):\n    return lst.pop()\n"


def test_lesson_drills_have_their_own_practice_page(client):
    register(client)
    assert len(DRILLS) >= 9
    page = client.get("/topics/python-basics/drills").get_data(as_text=True)
    assert "Lesson drills" in page and "Drill: every list operation" in page and "Two Sum" not in page
    exercises = client.get(PRACTICE).get_data(as_text=True)
    assert "Two Sum" in exercises and "Drill: every list operation" not in exercises
    assert f"0 of {N} solved" in exercises, "drills don't count as exercises"
    drill = client.get("/practice/drill-lists").get_data(as_text=True)
    assert 'id="reveal-all"' in drill and "All lesson drills" in drill
    assert drill.count('class="cell drill-cell"') == len(DRILLS["drill-lists"]["cells"])
    lesson = client.get("/topics/python-basics/lesson/7-lists").get_data(as_text=True)
    assert "/practice/drill-lists" in lesson and "Two Sum" in lesson
