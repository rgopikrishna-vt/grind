---
id: drill-types
title: Drill: variables and basic types
topic: Lesson drills
difficulty: easy
lesson: 3
layout: cells
---

## Prompt
Every basic type and conversion from this section, one cell each.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
# ---------- types ----------
def type_name(x):    # return the name of x's type, like "int" or "str"
    pass
def is_int(x):    # return True if x is an int
    pass
def is_none(x):    # return True if x is None (the right way)
    pass
# ---------- conversions ----------
def to_int(s):    # return the string s as an int
    pass
def to_float(s):    # return the string s as a float
    pass
def to_str(x):    # return x as a string
    pass
def truncate(x):    # return the float x with its decimal part cut off, as an int
    pass
def to_bool(x):    # return the truthiness of x as True or False
    pass
# ---------- truthiness ----------
def is_empty(seq):    # return True if seq (a list, str, dict...) is empty, using truthiness
    pass
def first_truthy(a, b):    # return a if a is truthy, otherwise b (one expression with or)
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert type_name(5) == "int"
assert is_int(5) == True
assert is_none(None) == True
assert to_int("42") == 42
assert to_float("2.5") == 2.5
assert to_str(3.5) == "3.5"
assert truncate(3.9) == 3
assert to_bool(0) == False
assert is_empty([]) == True
assert first_truthy("", "x") == "x"
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert type_name("a") == "str"
assert type_name(None) == "NoneType"
assert is_int(5.0) == False
assert is_none(0) == False  # 0 is not None
assert to_str(True) == "True"
assert truncate(-3.9) == -3  # int() cuts toward zero
assert to_bool("0") == True  # a non-empty string is truthy
assert to_bool([]) == False
assert is_empty("") == True
assert is_empty([0]) == False  # a list holding 0 is not empty
assert first_truthy("a", "x") == "a"
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
# ---------- types ----------
def type_name(x):    # return the name of x's type, like "int" or "str"
    return type(x).__name__
def is_int(x):    # return True if x is an int
    return isinstance(x, int)
def is_none(x):    # return True if x is None (the right way)
    return x is None
# ---------- conversions ----------
def to_int(s):    # return the string s as an int
    return int(s)
def to_float(s):    # return the string s as a float
    return float(s)
def to_str(x):    # return x as a string
    return str(x)
def truncate(x):    # return the float x with its decimal part cut off, as an int
    return int(x)
def to_bool(x):    # return the truthiness of x as True or False
    return bool(x)
# ---------- truthiness ----------
def is_empty(seq):    # return True if seq (a list, str, dict...) is empty, using truthiness
    return not seq
def first_truthy(a, b):    # return a if a is truthy, otherwise b (one expression with or)
    return a or b
```
