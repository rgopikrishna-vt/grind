---
id: drill-strings-basics
title: Drill: string basics
topic: Lesson drills
difficulty: easy
lesson: 6
layout: cells
---

## Prompt
Every basic string operation from this section, one cell each. Strings are **immutable**, so every function here **returns** a new value.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
# ---------- create and convert ----------
def str_empty():    # return an empty string
    pass
def str_from_int(n):    # return the number n as a string
    pass
def int_from_str(s):    # return the string of digits s as an int
    pass
def str_repeat(s, k):    # return s repeated k times
    pass
# ---------- read ----------
def str_len(s):    # return the number of characters
    pass
def str_first(s):    # return the first character
    pass
def str_char_at(s, i):    # return the character at index i
    pass
def str_last(s):    # return the last character
    pass
def str_contains(s, sub):    # return True if sub appears in s
    pass
# ---------- new strings ----------
def str_upper(s):    # return s in upper case
    pass
def str_lower(s):    # return s in lower case
    pass
def str_concat(a, b):    # return a and b joined end to end
    pass
def str_add_exclaim(s):    # return s with "!" added at the end
    pass
# ---------- characters and codes ----------
def char_code(c):    # return the number code of character c
    pass
def char_from_code(n):    # return the character with number code n
    pass
def letter_index(c):    # return 0 for 'a', 1 for 'b', ... 25 for 'z'
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert str_empty() == ""
assert str_from_int(42) == "42"
assert int_from_str("42") == 42
assert str_repeat("ab", 3) == "ababab"
assert str_len("hello") == 5
assert str_first("hello") == "h"
assert str_char_at("hello", 1) == "e"
assert str_last("hello") == "o"
assert str_contains("hello", "ell") == True
assert str_upper("hello") == "HELLO"
assert str_lower("HeLLo") == "hello"
assert str_concat("hello", " world") == "hello world"
assert str_add_exclaim("hi") == "hi!"
assert char_code("a") == 97
assert char_from_code(97) == "a"
assert letter_index("a") == 0
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert type(str_empty()) is str  # must be a str
assert str_from_int(-7) == "-7"
assert int_from_str("-7") == -7
assert str_repeat("x", 0) == ""  # zero repeats is empty
assert str_len("") == 0
assert str_char_at("hello", 4) == "o"  # the last index is len - 1
assert str_last("a") == "a"
assert str_contains("hello", "z") == False
assert str_upper("a1b") == "A1B"  # digits are unchanged
assert str_concat("", "x") == "x"
assert char_code("A") == 65  # uppercase comes first
assert letter_index("z") == 25
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
# ---------- create and convert ----------
def str_empty():    # return an empty string
    return ""
def str_from_int(n):    # return the number n as a string
    return str(n)
def int_from_str(s):    # return the string of digits s as an int
    return int(s)
def str_repeat(s, k):    # return s repeated k times
    return s * k
# ---------- read ----------
def str_len(s):    # return the number of characters
    return len(s)
def str_first(s):    # return the first character
    return s[0]
def str_char_at(s, i):    # return the character at index i
    return s[i]
def str_last(s):    # return the last character
    return s[-1]
def str_contains(s, sub):    # return True if sub appears in s
    return sub in s
# ---------- new strings ----------
def str_upper(s):    # return s in upper case
    return s.upper()
def str_lower(s):    # return s in lower case
    return s.lower()
def str_concat(a, b):    # return a and b joined end to end
    return a + b
def str_add_exclaim(s):    # return s with "!" added at the end
    return s + "!"
# ---------- characters and codes ----------
def char_code(c):    # return the number code of character c
    return ord(c)
def char_from_code(n):    # return the character with number code n
    return chr(n)
def letter_index(c):    # return 0 for 'a', 1 for 'b', ... 25 for 'z'
    return ord(c) - ord("a")
```
