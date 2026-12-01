---
id: drill-bits
title: Drill: binary and bit operators
topic: Lesson drills
difficulty: easy
lesson: 26
layout: cells
---

## Prompt
Every binary and bit trick from this section, one cell each.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
# ---------- binary ----------
def to_binary(n):    # return n in binary without the "0b" prefix
    pass
def from_binary(s):    # return the int written in binary by s
    pass
def count_ones(n):    # return how many 1 bits n has
    pass
# ---------- operators ----------
def bit_and(a, b):    # return a AND b
    pass
def bit_or(a, b):    # return a OR b
    pass
def bit_xor(a, b):    # return a XOR b
    pass
def shift_left(n, k):    # return n shifted left by k bits (n times 2**k)
    pass
def shift_right(n, k):    # return n shifted right by k bits
    pass
# ---------- tricks ----------
def is_power_of_two(n):    # return True if n is a power of two (n & (n - 1) trick)
    pass
def bit_is_set(n, i):    # return True if bit i of n is 1
    pass
def set_bit(n, i):    # return n with bit i turned on
    pass
def clear_bit(n, i):    # return n with bit i turned off
    pass
def single_number(nums):    # every number appears twice except one: return it using XOR
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert to_binary(5) == "101"
assert from_binary("101") == 5
assert count_ones(7) == 3
assert bit_and(6, 3) == 2
assert bit_or(6, 3) == 7
assert bit_xor(6, 3) == 5
assert shift_left(1, 4) == 16
assert shift_right(16, 2) == 4
assert is_power_of_two(8) == True
assert bit_is_set(5, 0) == True
assert set_bit(5, 1) == 7
assert clear_bit(7, 1) == 5
assert single_number([4, 1, 2, 1, 2]) == 4
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert to_binary(0) == "0"
assert count_ones(8) == 1
assert is_power_of_two(6) == False
assert is_power_of_two(0) == False
assert bit_is_set(5, 1) == False
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
# ---------- binary ----------
def to_binary(n):    # return n in binary without the "0b" prefix
    return bin(n)[2:]
def from_binary(s):    # return the int written in binary by s
    return int(s, 2)
def count_ones(n):    # return how many 1 bits n has
    return bin(n).count("1")
# ---------- operators ----------
def bit_and(a, b):    # return a AND b
    return a & b
def bit_or(a, b):    # return a OR b
    return a | b
def bit_xor(a, b):    # return a XOR b
    return a ^ b
def shift_left(n, k):    # return n shifted left by k bits (n times 2**k)
    return n << k
def shift_right(n, k):    # return n shifted right by k bits
    return n >> k
# ---------- tricks ----------
def is_power_of_two(n):    # return True if n is a power of two (n & (n - 1) trick)
    return n > 0 and n & (n - 1) == 0
def bit_is_set(n, i):    # return True if bit i of n is 1
    return (n >> i) & 1 == 1
def set_bit(n, i):    # return n with bit i turned on
    return n | (1 << i)
def clear_bit(n, i):    # return n with bit i turned off
    return n & ~(1 << i)
def single_number(nums):    # every number appears twice except one: return it using XOR
    x = 0
    for n in nums:
        x ^= n
    return x
```
