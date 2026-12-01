---
id: drill-functions
title: Drill: functions
topic: Lesson drills
difficulty: easy
lesson: 13
layout: cells
---

## Prompt
Every way of defining and calling functions from this section, one cell each.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
# ---------- parameters ----------
def power(base, exp=2):    # return base ** exp, where exp defaults to 2
    pass
def describe(name, age):    # return "NAME is AGE" (it will be called with keyword arguments)
    pass
def total(*nums):    # return the sum of any number of positional arguments
    pass
def settings(**opts):    # return the keyword arguments as a dict
    pass
def add_item(item, lst=None):    # append item to lst (a NEW list if none is given) and return it
    pass
# ---------- returns ----------
def min_max(nums):    # return (smallest, largest) as two values
    pass
def call_twice(f, x):    # return f(f(x)): functions can be passed as arguments
    pass
def unpack_call(f, args):    # call f with the items of the list args as separate arguments
    pass
def nothing():    # return nothing at all (the function's value is None) - but print 'hi' first
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj
def printed(fn):
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        fn()
    return buf.getvalue()

assert power(3) == 9
assert describe(age=30, name="Al") == "Al is 30"
assert total(1, 2, 3) == 6
assert settings(a=1, b=2) == {"a": 1, "b": 2}
assert add_item("a") == ["a"]
assert min_max([3, 1, 2]) == (1, 3)
assert call_twice(lambda n: n + 3, 1) == 7
assert unpack_call(max, [3, 9, 2]) == 9
assert nothing() == None
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj
def printed(fn):
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        fn()
    return buf.getvalue()

assert power(2, 5) == 32
assert total() == 0
assert (add_item("a"), add_item("b"))[1] == ["b"]  # the default list must not be shared between calls
assert printed(nothing) == "hi\n"  # it must print hi
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
# ---------- parameters ----------
def power(base, exp=2):    # return base ** exp, where exp defaults to 2
    return base ** exp
def describe(name, age):    # return "NAME is AGE" (it will be called with keyword arguments)
    return f"{name} is {age}"
def total(*nums):    # return the sum of any number of positional arguments
    return sum(nums)
def settings(**opts):    # return the keyword arguments as a dict
    return opts
def add_item(item, lst=None):    # append item to lst (a NEW list if none is given) and return it
    if lst is None:
        lst = []
    lst.append(item)
    return lst
# ---------- returns ----------
def min_max(nums):    # return (smallest, largest) as two values
    return min(nums), max(nums)
def call_twice(f, x):    # return f(f(x)): functions can be passed as arguments
    return f(f(x))
def unpack_call(f, args):    # call f with the items of the list args as separate arguments
    return f(*args)
def nothing():    # return nothing at all (the function's value is None) - but print 'hi' first
    print("hi")
```
