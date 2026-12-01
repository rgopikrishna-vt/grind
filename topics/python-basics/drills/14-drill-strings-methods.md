---
id: drill-strings-methods
title: Drill: string slicing and methods
topic: Lesson drills
difficulty: easy
lesson: 14
layout: cells
---

## Prompt
Every slicing trick and string method from this section, one cell each. All of them **return** a new value.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
# ---------- slicing ----------
def str_slice(s, i, j):    # return the characters from i up to (not including) j
    pass
def str_from(s, i):    # return everything from index i to the end
    pass
def str_first_n(s, n):    # return the first n characters
    pass
def str_last_n(s, n):    # return the last n characters (n >= 1)
    pass
def str_reverse(s):    # return s reversed
    pass
def str_every_other(s):    # return every second character, starting with the first
    pass
def str_without_index(s, i):    # return s without the character at index i
    pass
def str_replace_at(s, i, c):    # return s with the character at index i replaced by c
    pass
def is_palindrome(s):    # return True if s reads the same backwards
    pass
# ---------- cleaning and case ----------
def str_strip(s):    # return s without leading and trailing whitespace
    pass
def str_replace(s, old, new):    # replace every old with new
    pass
def str_title(s):    # return s with the first letter of each word capitalised
    pass
# ---------- split and join ----------
def str_split_words(s):    # split on any whitespace into a list of words
    pass
def str_split_on(s, sep):    # split s on the separator sep
    pass
def str_join(words, sep):    # join the words with sep between them
    pass
def str_join_numbers(nums):    # join numbers with ", " between them (they must become strings first)
    pass
def str_build(parts):    # glue all the strings in parts together with nothing between (the fast way)
    pass
# ---------- search ----------
def str_find(s, sub):    # return the index of sub, or -1 if it isn't there
    pass
def str_count(s, sub):    # return how many times sub appears (non-overlapping)
    pass
def str_starts(s, p):    # return True if s starts with p
    pass
def str_ends(s, p):    # return True if s ends with p
    pass
# ---------- character tests ----------
def all_digits(s):    # return True if s is made only of digits
    pass
def all_letters(s):    # return True if s is made only of letters
    pass
def all_alnum(s):    # return True if s is made only of letters and digits
    pass
def sorted_letters(s):    # return the characters of s sorted, as a string
    pass
def is_anagram(a, b):    # return True if a and b use the same letters
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert str_slice("hello world", 0, 5) == "hello"
assert str_from("hello world", 6) == "world"
assert str_first_n("hello", 2) == "he"
assert str_last_n("hello", 3) == "llo"
assert str_reverse("abc") == "cba"
assert str_every_other("hello world") == "hlowrd"
assert str_without_index("abcd", 1) == "acd"
assert str_replace_at("cat", 0, "b") == "bat"
assert is_palindrome("racecar") == True
assert str_strip("  hi  ") == "hi"
assert str_replace("hello", "l", "L") == "heLLo"
assert str_title("hello world") == "Hello World"
assert str_split_words("  to be  or ") == ["to", "be", "or"]
assert str_split_on("a,b,c", ",") == ["a", "b", "c"]
assert str_join(["a", "b", "c"], "-") == "a-b-c"
assert str_join_numbers([1, 2, 3]) == "1, 2, 3"
assert str_build(["ab", "c", "d"]) == "abcd"
assert str_find("hello", "ll") == 2
assert str_count("banana", "a") == 3
assert str_starts("hello", "he") == True
assert str_ends("hello", "lo") == True
assert all_digits("123") == True
assert all_letters("abc") == True
assert all_alnum("abc123") == True
assert sorted_letters("cab") == "abc"
assert is_anagram("listen", "silent") == True
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj

assert str_slice("hi", 5, 9) == ""  # slices never raise
assert is_palindrome("ab") == False
assert str_split_on("a,,b", ",") == ["a", "", "b"]  # empty pieces are kept
assert str_find("hello", "z") == -1  # missing gives -1
assert str_count("aaa", "aa") == 1  # matches do not overlap
assert str_starts("hello", "lo") == False
assert all_digits("12a") == False
assert all_letters("ab1") == False
assert all_alnum("a b") == False
assert is_anagram("ab", "abb") == False
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
# ---------- slicing ----------
def str_slice(s, i, j):    # return the characters from i up to (not including) j
    return s[i:j]
def str_from(s, i):    # return everything from index i to the end
    return s[i:]
def str_first_n(s, n):    # return the first n characters
    return s[:n]
def str_last_n(s, n):    # return the last n characters (n >= 1)
    return s[-n:]
def str_reverse(s):    # return s reversed
    return s[::-1]
def str_every_other(s):    # return every second character, starting with the first
    return s[::2]
def str_without_index(s, i):    # return s without the character at index i
    return s[:i] + s[i + 1:]
def str_replace_at(s, i, c):    # return s with the character at index i replaced by c
    return s[:i] + c + s[i + 1:]
def is_palindrome(s):    # return True if s reads the same backwards
    return s == s[::-1]
# ---------- cleaning and case ----------
def str_strip(s):    # return s without leading and trailing whitespace
    return s.strip()
def str_replace(s, old, new):    # replace every old with new
    return s.replace(old, new)
def str_title(s):    # return s with the first letter of each word capitalised
    return s.title()
# ---------- split and join ----------
def str_split_words(s):    # split on any whitespace into a list of words
    return s.split()
def str_split_on(s, sep):    # split s on the separator sep
    return s.split(sep)
def str_join(words, sep):    # join the words with sep between them
    return sep.join(words)
def str_join_numbers(nums):    # join numbers with ", " between them (they must become strings first)
    return ", ".join(map(str, nums))
def str_build(parts):    # glue all the strings in parts together with nothing between (the fast way)
    return "".join(parts)
# ---------- search ----------
def str_find(s, sub):    # return the index of sub, or -1 if it isn't there
    return s.find(sub)
def str_count(s, sub):    # return how many times sub appears (non-overlapping)
    return s.count(sub)
def str_starts(s, p):    # return True if s starts with p
    return s.startswith(p)
def str_ends(s, p):    # return True if s ends with p
    return s.endswith(p)
# ---------- character tests ----------
def all_digits(s):    # return True if s is made only of digits
    return s.isdigit()
def all_letters(s):    # return True if s is made only of letters
    return s.isalpha()
def all_alnum(s):    # return True if s is made only of letters and digits
    return s.isalnum()
def sorted_letters(s):    # return the characters of s sorted, as a string
    return "".join(sorted(s))
def is_anagram(a, b):    # return True if a and b use the same letters
    return sorted(a) == sorted(b)
```
