---
id: drill-dicts
title: Drill: every dict operation
topic: Lesson drills
difficulty: easy
lesson: 9
layout: cells
---

## Prompt
Every dict operation from this section and the big summary table, one cell each.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
# ---------- create ----------
def dict_empty():    # return an empty dict
    pass
def dict_from_lists(keys, vals):    # return a dict pairing keys[i] with vals[i]
    pass
def dict_from_pairs(pairs):    # return a dict from a list of (key, value) pairs
    pass
def dict_squares(nums):    # dict comprehension: {n: n * n} for every n
    pass
def dict_invert(d):    # dict comprehension: swap keys and values
    pass
# ---------- add and update ----------
def dict_set(d, k, v):    # add or update key k with value v, in place (no return needed)
    pass
def dict_count_up(d, x):    # add 1 to d[x], starting from 0 if missing, in place (no return needed)
    pass
def dict_group(d, k, x):    # append x to the list at d[k], creating the list if missing, in place (no return needed)
    pass
def dict_update(d, other):    # copy every key of other into d (other wins), in place (no return needed)
    pass
def dict_merge(a, b):    # return a NEW dict with a's and b's keys (b wins)
    pass
# ---------- remove ----------
def dict_delete(d, k):    # delete key k, in place (no return needed)
    pass
def dict_pop(d, k):    # remove k and return its value (k is present)
    pass
def dict_pop_or_none(d, k):    # remove k and return its value, or None if missing
    pass
def dict_pop_last(d):    # remove the most recently inserted pair and return it as (key, value)
    pass
def dict_clear(d):    # remove every key, in place (no return needed)
    pass
# ---------- read and search ----------
def dict_get(d, k):    # return the value for k (k is always present)
    pass
def dict_get_or(d, k, default):    # return the value for k, or default if k is missing
    pass
def dict_has(d, k):    # return True if k is a KEY
    pass
def dict_has_value(d, v):    # return True if v is one of the VALUES
    pass
def dict_len(d):    # return the number of keys
    pass
def dict_key_of_max(d):    # return the key with the largest value
    pass
# ---------- whole dict ----------
def dict_keys(d):    # return a list of the keys
    pass
def dict_values(d):    # return a list of the values
    pass
def dict_items(d):    # return a list of (key, value) pairs
    pass
def dict_sorted_keys(d):    # return the keys in sorted order
    pass
def dict_by_value(d):    # return (key, value) pairs sorted by value, smallest first
    pass
def dict_copy(d):    # return a shallow copy
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert dict_empty() == {}
assert dict_from_lists(["a", "b"], [1, 2]) == {"a": 1, "b": 2}
assert dict_from_pairs([("a", 1), ("b", 2)]) == {"a": 1, "b": 2}
assert dict_squares([1, 2, 3]) == {1: 1, 2: 4, 3: 9}
assert dict_invert({"a": 1, "b": 2}) == {1: "a", 2: "b"}
assert after(dict_set, {"a": 1}, "b", 2) == {"a": 1, "b": 2}
assert after(dict_count_up, {"a": 1}, "a") == {"a": 2}
assert after(dict_group, {}, "a", 1) == {"a": [1]}
assert after(dict_update, {"a": 1}, {"a": 9, "b": 2}) == {"a": 9, "b": 2}
assert dict_merge({"x": 1, "y": 2}, {"y": 9}) == {"x": 1, "y": 9}
assert after(dict_delete, {"a": 1, "b": 2}, "a") == {"b": 2}
assert dict_pop({"a": 1}, "a") == 1
assert dict_pop_or_none({"a": 1}, "a") == 1
assert dict_pop_last({"a": 1, "b": 2}) == ("b", 2)
assert after(dict_clear, {"a": 1}) == {}
assert dict_get({"a": 1}, "a") == 1
assert dict_get_or({"a": 1}, "z", 0) == 0
assert dict_has({"a": 1}, "a") == True
assert dict_has_value({"a": 1}, 1) == True
assert dict_len({"a": 1, "b": 2}) == 2
assert dict_key_of_max({"a": 1, "b": 5, "c": 2}) == "b"
assert dict_keys({"a": 1, "b": 2}) == ["a", "b"]
assert dict_values({"a": 1, "b": 2}) == [1, 2]
assert dict_items({"a": 1, "b": 2}) == [("a", 1), ("b", 2)]
assert dict_sorted_keys({"b": 1, "a": 2}) == ["a", "b"]
assert dict_by_value({"a": 3, "b": 1}) == [("b", 1), ("a", 3)]
assert dict_copy({"a": 1}) == {"a": 1}
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert type(dict_empty()) is dict  # must be a dict
assert after(dict_set, {"a": 1}, "a", 5) == {"a": 5}  # an existing key is updated
assert after(dict_count_up, {}, "a") == {"a": 1}  # a missing key starts from 0
assert after(dict_group, {"a": [1]}, "a", 2) == {"a": [1, 2]}
assert after(dict_merge, {"x": 1}, {"y": 2}) == {"x": 1}  # a is unchanged
assert after(dict_pop, {"a": 1}, "a") == {}  # the key is gone
assert dict_pop_or_none({}, "a") == None  # no KeyError
assert dict_get_or({"a": 1}, "a", 0) == 1
assert dict_has({"a": 1}, 1) == False  # checks keys, not values
assert dict_has_value({"a": 1}, "a") == False
assert dict_copy({"a": 1}) is not dict_copy({"a": 1})  # a new dict
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
# ---------- create ----------
def dict_empty():    # return an empty dict
    return {}
def dict_from_lists(keys, vals):    # return a dict pairing keys[i] with vals[i]
    return dict(zip(keys, vals))
def dict_from_pairs(pairs):    # return a dict from a list of (key, value) pairs
    return dict(pairs)
def dict_squares(nums):    # dict comprehension: {n: n * n} for every n
    return {n: n * n for n in nums}
def dict_invert(d):    # dict comprehension: swap keys and values
    return {v: k for k, v in d.items()}
# ---------- add and update ----------
def dict_set(d, k, v):    # add or update key k with value v, in place (no return needed)
    d[k] = v
def dict_count_up(d, x):    # add 1 to d[x], starting from 0 if missing, in place (no return needed)
    d[x] = d.get(x, 0) + 1
def dict_group(d, k, x):    # append x to the list at d[k], creating the list if missing, in place (no return needed)
    d.setdefault(k, []).append(x)
def dict_update(d, other):    # copy every key of other into d (other wins), in place (no return needed)
    d.update(other)
def dict_merge(a, b):    # return a NEW dict with a's and b's keys (b wins)
    return a | b
# ---------- remove ----------
def dict_delete(d, k):    # delete key k, in place (no return needed)
    del d[k]
def dict_pop(d, k):    # remove k and return its value (k is present)
    return d.pop(k)
def dict_pop_or_none(d, k):    # remove k and return its value, or None if missing
    return d.pop(k, None)
def dict_pop_last(d):    # remove the most recently inserted pair and return it as (key, value)
    return d.popitem()
def dict_clear(d):    # remove every key, in place (no return needed)
    d.clear()
# ---------- read and search ----------
def dict_get(d, k):    # return the value for k (k is always present)
    return d[k]
def dict_get_or(d, k, default):    # return the value for k, or default if k is missing
    return d.get(k, default)
def dict_has(d, k):    # return True if k is a KEY
    return k in d
def dict_has_value(d, v):    # return True if v is one of the VALUES
    return v in d.values()
def dict_len(d):    # return the number of keys
    return len(d)
def dict_key_of_max(d):    # return the key with the largest value
    return max(d, key=d.get)
# ---------- whole dict ----------
def dict_keys(d):    # return a list of the keys
    return list(d)
def dict_values(d):    # return a list of the values
    return list(d.values())
def dict_items(d):    # return a list of (key, value) pairs
    return list(d.items())
def dict_sorted_keys(d):    # return the keys in sorted order
    return sorted(d)
def dict_by_value(d):    # return (key, value) pairs sorted by value, smallest first
    return sorted(d.items(), key=lambda kv: kv[1])
def dict_copy(d):    # return a shallow copy
    return d.copy()
```
