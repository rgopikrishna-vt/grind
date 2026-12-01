---
id: drill-collections
title: Drill: deque, defaultdict and Counter
topic: Lesson drills
difficulty: easy
lesson: 23
layout: cells
---

## Prompt
Every `collections` operation from this section, one cell each. `deque`, `defaultdict` and `Counter` are already imported.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
from collections import deque, defaultdict, Counter

# ---------- deque ----------
def deque_empty():    # return an empty deque
    pass
def deque_from(items):    # return a deque holding the items
    pass
def deque_append(dq, x):    # add x at the right end, in place (no return needed)
    pass
def deque_append_left(dq, x):    # add x at the left end, in place (no return needed)
    pass
def deque_extend_left(dq, items):    # add each item at the left end, one by one, in place (no return needed)
    pass
def deque_pop(dq):    # remove and return the rightmost item
    pass
def deque_pop_left(dq):    # remove and return the leftmost item
    pass
def deque_peek_left(dq):    # return the leftmost item without removing it
    pass
def deque_peek_right(dq):    # return the rightmost item without removing it
    pass
def deque_rotate(dq, k):    # rotate right by k steps, in place (no return needed)
    pass
def deque_last_k(k):    # return an empty deque that keeps only the last k items
    pass
# ---------- defaultdict ----------
def counter_dict():    # return a defaultdict where missing keys start at 0
    pass
def group_dict():    # return a defaultdict where missing keys start as an empty list
    pass
def group_by_len(words):    # return a dict: length -> list of words with that length (use defaultdict)
    pass
def count_with_defaultdict(items):    # count each item with a defaultdict(int), return a plain dict
    pass
# ---------- Counter ----------
def count_items(items):    # return a Counter of the items
    pass
def count_of(items, x):    # return how many times x appears, using a Counter (0 if never)
    pass
def most_common_item(items):    # return the single most common item
    pass
def top_k(items, k):    # return the k most common (item, count) pairs
    pass
def same_letters(a, b):    # return True if a and b have exactly the same letter counts
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj
def fill(dq, items):
    for x in items:
        dq.append(x)
    return dq

assert deque_empty() == deque()
assert deque_from([1, 2]) == deque([1, 2])
assert after(deque_append, deque([1]), 2) == deque([1, 2])
assert after(deque_append_left, deque([1]), 0) == deque([0, 1])
assert after(deque_extend_left, deque([9]), [1, 2]) == deque([2, 1, 9])  # they arrive reversed
assert deque_pop(deque([1, 2, 3])) == 3
assert deque_pop_left(deque([1, 2, 3])) == 1
assert deque_peek_left(deque([1, 2, 3])) == 1
assert deque_peek_right(deque([1, 2, 3])) == 3
assert after(deque_rotate, deque([1, 2, 3, 4]), 1) == deque([4, 1, 2, 3])
assert deque_last_k(2).maxlen == 2
assert counter_dict()["x"] == 0
assert group_dict()["x"] == []
assert group_by_len(["a", "bb", "c"]) == {1: ["a", "c"], 2: ["bb"]}
assert count_with_defaultdict("aab") == {"a": 2, "b": 1}
assert count_items("aab") == {"a": 2, "b": 1}
assert count_of("aab", "a") == 2
assert most_common_item("abacab") == "a"
assert top_k("aaabbc", 2) == [("a", 3), ("b", 2)]
assert same_letters("listen", "silent") == True
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj
def fill(dq, items):
    for x in items:
        dq.append(x)
    return dq

assert type(deque_empty()) is deque  # must be a deque
assert after(deque_pop, deque([1, 2, 3])) == deque([1, 2])
assert after(deque_pop_left, deque([1, 2, 3])) == deque([2, 3])
assert after(deque_peek_left, deque([1, 2, 3])) == deque([1, 2, 3])  # must not remove it
assert fill(deque_last_k(2), [1, 2, 3]) == deque([2, 3])  # the oldest falls off
assert type(counter_dict()) is defaultdict
assert type(count_items([])) is Counter
assert count_of("aab", "z") == 0  # missing keys read as 0
assert same_letters("aab", "abb") == False
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
from collections import deque, defaultdict, Counter

# ---------- deque ----------
def deque_empty():    # return an empty deque
    return deque()
def deque_from(items):    # return a deque holding the items
    return deque(items)
def deque_append(dq, x):    # add x at the right end, in place (no return needed)
    dq.append(x)
def deque_append_left(dq, x):    # add x at the left end, in place (no return needed)
    dq.appendleft(x)
def deque_extend_left(dq, items):    # add each item at the left end, one by one, in place (no return needed)
    dq.extendleft(items)
def deque_pop(dq):    # remove and return the rightmost item
    return dq.pop()
def deque_pop_left(dq):    # remove and return the leftmost item
    return dq.popleft()
def deque_peek_left(dq):    # return the leftmost item without removing it
    return dq[0]
def deque_peek_right(dq):    # return the rightmost item without removing it
    return dq[-1]
def deque_rotate(dq, k):    # rotate right by k steps, in place (no return needed)
    dq.rotate(k)
def deque_last_k(k):    # return an empty deque that keeps only the last k items
    return deque(maxlen=k)
# ---------- defaultdict ----------
def counter_dict():    # return a defaultdict where missing keys start at 0
    return defaultdict(int)
def group_dict():    # return a defaultdict where missing keys start as an empty list
    return defaultdict(list)
def group_by_len(words):    # return a dict: length -> list of words with that length (use defaultdict)
    groups = defaultdict(list)
    for w in words:
        groups[len(w)].append(w)
    return dict(groups)
def count_with_defaultdict(items):    # count each item with a defaultdict(int), return a plain dict
    counts = defaultdict(int)
    for x in items:
        counts[x] += 1
    return dict(counts)
# ---------- Counter ----------
def count_items(items):    # return a Counter of the items
    return Counter(items)
def count_of(items, x):    # return how many times x appears, using a Counter (0 if never)
    return Counter(items)[x]
def most_common_item(items):    # return the single most common item
    return Counter(items).most_common(1)[0][0]
def top_k(items, k):    # return the k most common (item, count) pairs
    return Counter(items).most_common(k)
def same_letters(a, b):    # return True if a and b have exactly the same letter counts
    return Counter(a) == Counter(b)
```
