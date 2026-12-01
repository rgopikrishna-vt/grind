---
id: drill-heapq
title: Drill: heapq
topic: Lesson drills
difficulty: easy
lesson: 24
layout: cells
---

## Prompt
Every `heapq` operation from this section, one cell each. `heapq` is already imported. A heap is a plain list kept in heap order, smallest item at index 0.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
import heapq

# ---------- min-heap ----------
def heap_push(heap, x):    # push x onto the heap, in place (no return needed)
    pass
def heap_pop(heap):    # remove and return the smallest item
    pass
def heap_peek(heap):    # return the smallest item without removing it
    pass
def heapify_list(lst):    # turn lst into a heap, in place (no return needed)
    pass
def heap_push_pop(heap, x):    # push x, then pop and return the smallest (one call)
    pass
def heap_sorted(nums):    # return nums sorted by heapifying a copy and popping everything
    pass
# ---------- max-heap and pairs ----------
def max_heap_push(heap, x):    # push x onto a MAX-heap stored as negatives, in place (no return needed)
    pass
def max_heap_pop(heap):    # pop and return the LARGEST item of a max-heap stored as negatives
    pass
def push_task(heap, priority, name):    # push (priority, name) so the lowest priority comes out first, in place (no return needed)
    pass
# ---------- helpers ----------
def k_smallest(nums, k):    # return the k smallest numbers, smallest first
    pass
def k_largest(nums, k):    # return the k largest numbers, largest first
    pass
def kth_largest(nums, k):    # return the kth largest, keeping a min-heap of size k
    pass
def merge_sorted(a, b):    # return one sorted list from two sorted lists
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert sorted(after(heap_push, [1, 5], 3)) == [1, 3, 5]
assert heap_pop([1, 3, 2]) == 1
assert heap_peek([1, 3, 2]) == 1
assert after(heapify_list, [5, 3, 1])[0] == 1
assert heap_push_pop([2, 5], 1) == 1
assert heap_sorted([3, 1, 2]) == [1, 2, 3]
assert after(max_heap_push, [], 5) == [-5]
assert max_heap_pop([-9, -1, -5]) == 9
assert after(push_task, [], 2, "b") == [(2, "b")]
assert k_smallest([5, 1, 4, 2], 2) == [1, 2]
assert k_largest([5, 1, 4, 2], 2) == [5, 4]
assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
assert merge_sorted([1, 4], [2, 3]) == [1, 2, 3, 4]
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert after(heap_push, [2, 5], 1)[0] == 1  # the smallest moves to index 0
assert after(heap_pop, [1, 3, 2])[0] == 2  # the next smallest moves up
assert len(after(heap_peek, [1, 3, 2])) == 3  # nothing removed
assert heap_push_pop([2, 5], 9) == 2
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
import heapq

# ---------- min-heap ----------
def heap_push(heap, x):    # push x onto the heap, in place (no return needed)
    heapq.heappush(heap, x)
def heap_pop(heap):    # remove and return the smallest item
    return heapq.heappop(heap)
def heap_peek(heap):    # return the smallest item without removing it
    return heap[0]
def heapify_list(lst):    # turn lst into a heap, in place (no return needed)
    heapq.heapify(lst)
def heap_push_pop(heap, x):    # push x, then pop and return the smallest (one call)
    return heapq.heappushpop(heap, x)
def heap_sorted(nums):    # return nums sorted by heapifying a copy and popping everything
    h = list(nums)
    heapq.heapify(h)
    return [heapq.heappop(h) for _ in range(len(h))]
# ---------- max-heap and pairs ----------
def max_heap_push(heap, x):    # push x onto a MAX-heap stored as negatives, in place (no return needed)
    heapq.heappush(heap, -x)
def max_heap_pop(heap):    # pop and return the LARGEST item of a max-heap stored as negatives
    return -heapq.heappop(heap)
def push_task(heap, priority, name):    # push (priority, name) so the lowest priority comes out first, in place (no return needed)
    heapq.heappush(heap, (priority, name))
# ---------- helpers ----------
def k_smallest(nums, k):    # return the k smallest numbers, smallest first
    return heapq.nsmallest(k, nums)
def k_largest(nums, k):    # return the k largest numbers, largest first
    return heapq.nlargest(k, nums)
def kth_largest(nums, k):    # return the kth largest, keeping a min-heap of size k
    h = []
    for n in nums:
        heapq.heappush(h, n)
        if len(h) > k:
            heapq.heappop(h)
    return h[0]
def merge_sorted(a, b):    # return one sorted list from two sorted lists
    return list(heapq.merge(a, b))
```
