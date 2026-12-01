---
id: drill-closures
title: Drill: scope, closures and nonlocal
topic: Lesson drills
difficulty: easy
lesson: 18
layout: cells
---

## Prompt
Every scope and closure pattern from this section, one cell each.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
# ---------- closures ----------
def make_multiplier(n):    # return a function that multiplies its argument by n
    pass
def make_counter():    # return a function that returns 1, 2, 3, ... on each call (use nonlocal)
    pass
def make_accumulator():    # return a function add(x) that returns the running total of everything added
    pass
def make_greeters(names):    # return a list of functions, each returning 'hi NAME' for its own name (watch late binding)
    pass
# ---------- scope ----------
def shadow(x):    # set a LOCAL variable x to x * 2 and return it (the global X stays 10)
    pass
def read_global():    # return the global X plus 1, without changing X
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj
X = 10

def calls(f, n):
    return [f() for _ in range(n)]

def feed(f, xs):
    return [f(x) for x in xs]

assert make_multiplier(3)(5) == 15
assert calls(make_counter(), 3) == [1, 2, 3]
assert feed(make_accumulator(), [5, 10, 1]) == [5, 15, 16]
assert [f() for f in make_greeters(["a", "b"])] == ["hi a", "hi b"]  # a plain lambda would see the last name only
assert shadow(4) == 8
assert read_global() == 11
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj
X = 10

def calls(f, n):
    return [f() for _ in range(n)]

def feed(f, xs):
    return [f(x) for x in xs]

assert calls(make_counter(), 1) == [1]  # each counter starts fresh
assert (shadow(5), X) == (10, 10)  # the global X is untouched
assert (read_global(), X) == (11, 10)  # X itself is still 10
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
# ---------- closures ----------
def make_multiplier(n):    # return a function that multiplies its argument by n
    def mul(x):
        return x * n
    return mul
def make_counter():    # return a function that returns 1, 2, 3, ... on each call (use nonlocal)
    count = 0
    def step():
        nonlocal count
        count += 1
        return count
    return step
def make_accumulator():    # return a function add(x) that returns the running total of everything added
    total = 0
    def add(x):
        nonlocal total
        total += x
        return total
    return add
def make_greeters(names):    # return a list of functions, each returning 'hi NAME' for its own name (watch late binding)
    return [lambda n=n: f"hi {n}" for n in names]
# ---------- scope ----------
def shadow(x):    # set a LOCAL variable x to x * 2 and return it (the global X stays 10)
    x = x * 2
    return x
def read_global():    # return the global X plus 1, without changing X
    return X + 1
```
