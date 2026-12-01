---
id: drill-conditionals
title: Drill: if / elif / else
topic: Lesson drills
difficulty: easy
lesson: 11
layout: cells
---

## Prompt
Every kind of conditional from this section, one cell each.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
# ---------- if / elif / else ----------
def sign(n):    # return "positive", "negative" or "zero"
    pass
def grade(score):    # return "A" for 90+, "B" for 80+, "C" for 70+, otherwise "F"
    pass
def fizzbuzz(n):    # return "FizzBuzz" if n divides by 15, "Fizz" by 3, "Buzz" by 5, else str(n)
    pass
# ---------- conditions ----------
def is_teen(age):    # return True if 13 <= age <= 19
    pass
def is_weekend(day):    # return True if day is "Sat" or "Sun" (use in)
    pass
def safe_divide(a, b):    # return a / b, or None if b is 0
    pass
def first_or_default(lst, default):    # return lst[0], or default if lst is empty (truthiness)
    pass
# ---------- match ----------
def http_status(code):    # match/case: 200 -> "OK", 404 -> "Not Found", anything else -> "Other"
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert sign(5) == "positive"
assert grade(95) == "A"
assert fizzbuzz(15) == "FizzBuzz"
assert is_teen(15) == True
assert is_weekend("Sun") == True
assert safe_divide(6, 3) == 2.0
assert first_or_default([5, 6], 0) == 5
assert http_status(200) == "OK"
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert sign(-2) == "negative"
assert sign(0) == "zero"
assert grade(80) == "B"
assert grade(10) == "F"
assert fizzbuzz(9) == "Fizz"
assert fizzbuzz(10) == "Buzz"
assert fizzbuzz(7) == "7"
assert is_teen(20) == False
assert is_weekend("Mon") == False
assert safe_divide(1, 0) == None
assert first_or_default([], 0) == 0
assert http_status(404) == "Not Found"
assert http_status(500) == "Other"
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
# ---------- if / elif / else ----------
def sign(n):    # return "positive", "negative" or "zero"
    if n > 0:
        return "positive"
    elif n < 0:
        return "negative"
    else:
        return "zero"
def grade(score):    # return "A" for 90+, "B" for 80+, "C" for 70+, otherwise "F"
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    return "F"
def fizzbuzz(n):    # return "FizzBuzz" if n divides by 15, "Fizz" by 3, "Buzz" by 5, else str(n)
    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)
# ---------- conditions ----------
def is_teen(age):    # return True if 13 <= age <= 19
    return 13 <= age <= 19
def is_weekend(day):    # return True if day is "Sat" or "Sun" (use in)
    return day in ("Sat", "Sun")
def safe_divide(a, b):    # return a / b, or None if b is 0
    if b == 0:
        return None
    return a / b
def first_or_default(lst, default):    # return lst[0], or default if lst is empty (truthiness)
    return lst[0] if lst else default
# ---------- match ----------
def http_status(code):    # match/case: 200 -> "OK", 404 -> "Not Found", anything else -> "Other"
    match code:
        case 200:
            return "OK"
        case 404:
            return "Not Found"
        case _:
            return "Other"
```
