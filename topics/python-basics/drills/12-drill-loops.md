---
id: drill-loops
title: Drill: while and for loops
topic: Lesson drills
difficulty: easy
lesson: 12
layout: cells
---

## Prompt
Every loop pattern from this section, one cell each.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
# ---------- for and range ----------
def count_up(n):    # return [1, 2, ..., n] using a for loop and range
    pass
def evens_below(n):    # return the even numbers from 0 up to (not including) n, using range with a step
    pass
def count_down(n):    # return [n, n-1, ..., 1] using range with a negative step
    pass
def total(nums):    # add up nums with a for loop (no sum())
    pass
def count_vowels(s):    # return how many characters of s are vowels
    pass
# ---------- while ----------
def digits_sum(n):    # return the sum of the digits of n, using a while loop
    pass
def halvings(n):    # return how many times n can be halved (//2) before it reaches 1
    pass
# ---------- break, continue, else ----------
def first_negative(nums):    # return the first negative number, or None (use break or return inside the loop)
    pass
def skip_zeros(nums):    # return nums without zeros, using continue
    pass
def is_prime(n):    # return True if n is prime (for/else: the else runs when no break happened)
    pass
# ---------- nested ----------
def pairs(n):    # return every (i, j) with 0 <= i < j < n
    pass
def times_table(n):    # return an n x n list of lists where row i, column j holds (i+1)*(j+1)
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert count_up(3) == [1, 2, 3]
assert evens_below(7) == [0, 2, 4, 6]
assert count_down(3) == [3, 2, 1]
assert total([1, 2, 3]) == 6
assert count_vowels("banana") == 3
assert digits_sum(1234) == 10
assert halvings(8) == 3
assert first_negative([3, -1, -5]) == -1
assert skip_zeros([0, 1, 0, 2]) == [1, 2]
assert is_prime(7) == True
assert pairs(3) == [(0, 1), (0, 2), (1, 2)]
assert times_table(2) == [[1, 2], [2, 4]]
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert count_up(0) == []
assert total([]) == 0
assert digits_sum(0) == 0
assert halvings(1) == 0
assert first_negative([1, 2]) == None
assert is_prime(9) == False
assert is_prime(1) == False
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
# ---------- for and range ----------
def count_up(n):    # return [1, 2, ..., n] using a for loop and range
    out = []
    for i in range(1, n + 1):
        out.append(i)
    return out
def evens_below(n):    # return the even numbers from 0 up to (not including) n, using range with a step
    return list(range(0, n, 2))
def count_down(n):    # return [n, n-1, ..., 1] using range with a negative step
    return list(range(n, 0, -1))
def total(nums):    # add up nums with a for loop (no sum())
    t = 0
    for n in nums:
        t += n
    return t
def count_vowels(s):    # return how many characters of s are vowels
    n = 0
    for c in s:
        if c in "aeiou":
            n += 1
    return n
# ---------- while ----------
def digits_sum(n):    # return the sum of the digits of n, using a while loop
    t = 0
    while n > 0:
        t += n % 10
        n //= 10
    return t
def halvings(n):    # return how many times n can be halved (//2) before it reaches 1
    k = 0
    while n > 1:
        n //= 2
        k += 1
    return k
# ---------- break, continue, else ----------
def first_negative(nums):    # return the first negative number, or None (use break or return inside the loop)
    for n in nums:
        if n < 0:
            return n
    return None
def skip_zeros(nums):    # return nums without zeros, using continue
    out = []
    for n in nums:
        if n == 0:
            continue
        out.append(n)
    return out
def is_prime(n):    # return True if n is prime (for/else: the else runs when no break happened)
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            break
    else:
        return True
    return False
# ---------- nested ----------
def pairs(n):    # return every (i, j) with 0 <= i < j < n
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            out.append((i, j))
    return out
def times_table(n):    # return an n x n list of lists where row i, column j holds (i+1)*(j+1)
    return [[(i + 1) * (j + 1) for j in range(n)] for i in range(n)]
```
