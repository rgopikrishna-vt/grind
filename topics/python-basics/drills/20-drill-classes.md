---
id: drill-classes
title: Drill: classes and objects
topic: Lesson drills
difficulty: easy
lesson: 20
layout: cells
---

## Prompt
Every class feature from this section, one cell each. Each cell defines a small class.

Write each function, then press **▶ Run** (or Shift+Enter). The cell calls it with fixed inputs and shows what it returned next to what was expected, then says **Correct** or **Wrong**. Functions marked **in place** change the argument and need no `return`; the check shows what the argument became. **Show answer** reveals one cell, **Reveal all answers** shows every answer.

## Starter
```python
# ---------- basics ----------
def make_point(x, y):    # define a class Point with x and y attributes set in __init__, and return Point(x, y)
    pass
def make_counter_obj():    # define a class Counter with count = 0 and a method inc() that adds 1 and returns the count; return a Counter()
    pass
def make_dog(name):    # define Dog with __repr__ returning "Dog(NAME)"; return repr(Dog(name))
    pass
def equal_points(a, b):    # define Point with __eq__ comparing x and y; return Point(*a) == Point(*b)
    pass
# ---------- inheritance and class attributes ----------
def animal_sounds():    # define Animal.speak() -> "...", and Cat(Animal) overriding speak() -> "meow"; return [Animal().speak(), Cat().speak()]
    pass
def super_init(name, lives):    # define Animal(name) and Cat(Animal) whose __init__ calls super().__init__(name) and also stores lives; return (cat.name, cat.lives)
    pass
def shared_count(n):    # define a class with a class attribute made = 0 that __init__ increments; create n objects and return the class's made
    pass
def sortable(nums):    # define Box(value) with __lt__ comparing values; return the values of sorted([Box(n) for n in nums])
    pass
```

## Examples
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj
def use_counter(c):
    return [c.inc(), c.inc(), c.inc()]

assert (make_point(1, 2).x, make_point(1, 2).y) == (1, 2)
assert use_counter(make_counter_obj()) == [1, 2, 3]
assert make_dog("Rex") == "Dog(Rex)"
assert equal_points((1, 2), (1, 2)) == True  # without __eq__ two objects are never equal
assert animal_sounds() == ["...", "meow"]
assert super_init("Tom", 9) == ("Tom", 9)
assert shared_count(3) == 3
assert sortable([3, 1, 2]) == [1, 2, 3]
```

## Tests
```python
def after(fn, obj, *args):
    fn(obj, *args)
    return obj
def use_counter(c):
    return [c.inc(), c.inc(), c.inc()]

assert equal_points((1, 2), (2, 1)) == False
```

## Hints
- In-place operations are methods or assignments that change the object and return `None`. Everything else returns a value.

## Solution
```python
# ---------- basics ----------
def make_point(x, y):    # define a class Point with x and y attributes set in __init__, and return Point(x, y)
    class Point:
        def __init__(self, x, y):
            self.x = x
            self.y = y
    return Point(x, y)
def make_counter_obj():    # define a class Counter with count = 0 and a method inc() that adds 1 and returns the count; return a Counter()
    class Counter:
        def __init__(self):
            self.count = 0
        def inc(self):
            self.count += 1
            return self.count
    return Counter()
def make_dog(name):    # define Dog with __repr__ returning "Dog(NAME)"; return repr(Dog(name))
    class Dog:
        def __init__(self, name):
            self.name = name
        def __repr__(self):
            return f"Dog({self.name})"
    return repr(Dog(name))
def equal_points(a, b):    # define Point with __eq__ comparing x and y; return Point(*a) == Point(*b)
    class Point:
        def __init__(self, x, y):
            self.x, self.y = x, y
        def __eq__(self, other):
            return (self.x, self.y) == (other.x, other.y)
    return Point(*a) == Point(*b)
# ---------- inheritance and class attributes ----------
def animal_sounds():    # define Animal.speak() -> "...", and Cat(Animal) overriding speak() -> "meow"; return [Animal().speak(), Cat().speak()]
    class Animal:
        def speak(self):
            return "..."
    class Cat(Animal):
        def speak(self):
            return "meow"
    return [Animal().speak(), Cat().speak()]
def super_init(name, lives):    # define Animal(name) and Cat(Animal) whose __init__ calls super().__init__(name) and also stores lives; return (cat.name, cat.lives)
    class Animal:
        def __init__(self, name):
            self.name = name
    class Cat(Animal):
        def __init__(self, name, lives):
            super().__init__(name)
            self.lives = lives
    cat = Cat(name, lives)
    return cat.name, cat.lives
def shared_count(n):    # define a class with a class attribute made = 0 that __init__ increments; create n objects and return the class's made
    class Thing:
        made = 0
        def __init__(self):
            Thing.made += 1
    for _ in range(n):
        Thing()
    return Thing.made
def sortable(nums):    # define Box(value) with __lt__ comparing values; return the values of sorted([Box(n) for n in nums])
    class Box:
        def __init__(self, value):
            self.value = value
        def __lt__(self, other):
            return self.value < other.value
    return [b.value for b in sorted(Box(n) for n in nums)]
```
