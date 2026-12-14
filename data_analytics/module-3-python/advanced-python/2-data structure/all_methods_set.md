# Python Sets: Definition, Operations, and Methods

## What is a set?

A `set` is a built-in Python collection that stores **unique, hashable elements**.
Sets are mutable, so elements can be added or removed after creation.

```python
colors = {"red", "green", "blue"}
print(colors)
print(type(colors))  # <class 'set'>
```

Sets are useful when you need to remove duplicates, test membership, or perform
mathematical set operations.

## Important characteristics

- **Unique elements:** duplicate values are stored only once.
- **Unordered:** a set has no positional order you can rely on. Its displayed
  order may differ between runs.
- **No indexing or slicing:** use membership tests or iterate over the set.
- **Mutable collection:** add or remove elements with set methods.
- **Hashable elements only:** values such as numbers, strings, and tuples of
  hashable values can be elements. Lists, dictionaries, and other sets cannot.
- **Mixed element types are allowed** when each value is hashable.

```python
numbers = {1, 2, 2, 3}
print(numbers)  # {1, 2, 3}; order is not guaranteed

print(2 in numbers)  # True

for number in numbers:
    print(number)

# numbers[0]  # TypeError: sets do not support indexing
```

Values that compare equal are treated as duplicates. For example, `True` and `1`
compare equal and have compatible hashes, so they cannot be separate set
elements.

```python
values = {True, 1, 2}
print(values)  # Contains two elements: True/1 and 2
```

## Creating sets

### Set literal

Use braces with comma-separated values:

```python
fruits = {"apple", "banana", "orange"}
```

An empty pair of braces creates an empty **dictionary**, not a set.

```python
empty_dictionary = {}
empty_set = set()

print(type(empty_dictionary))  # <class 'dict'>
print(type(empty_set))         # <class 'set'>
```

### `set()` constructor

`set(iterable)` creates a set from an iterable. Duplicate elements are removed.

```python
letters = set("hello")
print(letters)  # {'h', 'e', 'l', 'o'}; order is not guaranteed

unique_numbers = set([1, 2, 2, 3])
print(unique_numbers)  # {1, 2, 3}
```

### Set comprehension

A set comprehension creates a set from an expression and an iterable:

```python
squares = {number ** 2 for number in range(1, 5)}
print(squares)  # {1, 4, 9, 16}; order is not guaranteed
```

## Adding elements

### `add(element)`

Adds one element. Adding an element that is already present has no effect.

```python
colors = {"red", "blue"}
colors.add("green")
colors.add("red")
print(colors)  # {'red', 'blue', 'green'}; order is not guaranteed
```

### `update(iterable, ...)`

Adds every element from one or more iterables. Strings are iterables, so a
string passed directly to `update` contributes its individual characters.

```python
colors = {"red"}
colors.update(["blue", "green"], {"yellow","red"})
print(colors)  # Contains red, blue, green, and yellow

letters = set()
letters.update("cat")
print(letters)  # Contains 'c', 'a', and 't'
```

## Removing elements

### `remove(element)`

Removes the element. Raises `KeyError` if the element is absent.

```python
colors = {"red", "blue"}
colors.remove("blue")
print(colors)  # {'red'}
```

### `discard(element)`

Removes the element if present. Does nothing if it is absent.

```python
colors = {"red", "blue"}
colors.discard("blue")
colors.discard("green")  # No error
print(colors)  # {'red'}
```

### `pop()`

Removes and returns an arbitrary element. It does **not** mean “remove the last
element,” because sets have no defined positional order. Raises `KeyError` if
the set is empty.

```python
colors = {"red", "blue"}
removed_color = colors.pop()
print(removed_color)  # Either element; do not rely on which one
print(colors)         # The remaining element
```

### `clear()`

Removes all elements, leaving the set empty.

```python
colors = {"red", "blue"}
colors.clear()
print(colors)  # set()
```

## Set operations

The examples use these two sets:

```python
a = {1, 2, 3}
b = {3, 4, 5}
```

### Union: all elements from either set

Use `|` or `union()`. Duplicates appear only once.

```python
print(a | b)          # {1, 2, 3, 4, 5}
print(a.union(b))     # {1, 2, 3, 4, 5}
```

### Intersection: elements present in both sets

Use `&` or `intersection()`.

```python
print(a & b)                 # {3}
print(a.intersection(b))     # {3}
```

### Difference: elements in the left set but not the right

Use `-` or `difference()`. Difference is directional:

```python
print(a - b)                 # {1, 2}
print(b - a)                 # {4, 5}
print(a.difference(b))       # {1, 2}
```

### Symmetric difference: elements in either set, but not both

Use `^` or `symmetric_difference()`.

```python
print(a ^ b)                         # {1, 2, 4, 5}
print(a.symmetric_difference(b))     # {1, 2, 4, 5}
```

The set-operation methods can take other iterables as arguments. The equivalent
operators (`|`, `&`, `-`, and `^`) require set operands.

## Updating a set with operations

These methods modify the set they are called on and return `None`.

```python
numbers = {1, 2}
numbers.update({2, 3})                 # Add all values
numbers.intersection_update({2, 3})    # Keep only shared values
print(numbers)                         # {2, 3}
```

The corresponding in-place operators are `|=`, `&=`, `-=`, and `^=`:

```python
numbers = {1, 2, 3}
numbers |= {3, 4}  # Union update
numbers &= {2, 3}  # Intersection update
numbers -= {2}     # Difference update
numbers ^= {3, 5}  # Symmetric-difference update
print(numbers)     # {5}
```

Available update methods:

```python
left = {1, 2, 3}
right = {3, 4}

left.update(right)                       # Union update
left.intersection_update({2, 3, 4})      # Keep intersection
left.difference_update({3})              # Remove values in argument
left.symmetric_difference_update({2, 5}) # Keep values in exactly one set
```

## Comparing sets

### Subset and superset

`A <= B` or `A.issubset(B)` is true when every element of `A` is in `B`.
`A < B` means `A` is a proper subset of `B` (a subset that is not equal).
`A >= B` or `A.issuperset(B)` checks whether `A` contains every element of `B`.
`A > B` means `A` is a proper superset of `B`.

```python
small = {1, 2}
large = {1, 2, 3}

print(small <= large)               # True
print(small < large)                # True
print(large.issuperset(small))      # True
print(large >= small)               # True
print(large > small)                # True
```

### Equality

Sets are equal when they contain the same elements, regardless of order.

```python
print({1, 2, 3} == {3, 2, 1})  # True
print({1, 2} != {1, 2, 3})     # True
```

### Disjoint sets

`isdisjoint(other)` returns `True` when the sets have no elements in common.

```python
print({1, 2}.isdisjoint({3, 4}))  # True
print({1, 2}.isdisjoint({2, 3}))  # False
```

## Copying a set

`copy()` makes a shallow copy. Changes to the copied set itself do not change
the original set.

```python
original = {1, 2, 3}
copied = original.copy()
copied.add(4)

print(original)  # {1, 2, 3}
print(copied)    # {1, 2, 3, 4}
```

## Built-in functions commonly used with sets

```python
numbers = {10, 20, 30}

print(len(numbers))       # 3
print(20 in numbers)      # True
print(40 not in numbers)  # True
print(sorted(numbers))    # [10, 20, 30]
```

`sorted()` returns a list; it does not change the set. `min()`, `max()`, and
`sum()` can also be used when the elements support those operations:

```python
print(min(numbers))  # 10
print(max(numbers))  # 30
print(sum(numbers))  # 60
```

## `frozenset`: an immutable set

`frozenset(iterable)` creates an immutable set. Its elements cannot be added or
removed. A `frozenset` can itself be an element of another set.

```python
fixed = frozenset([1, 2, 2, 3])
print(fixed)  # frozenset({1, 2, 3})

groups = {frozenset({1, 2}), frozenset({3, 4})}
print(len(groups))  # 2
```

## Common errors and reminders

```python
# invalid = {[1, 2], [3, 4]}  # TypeError: lists are unhashable
# invalid = {{1, 2}, {3, 4}}  # TypeError: sets are unhashable

valid = {(1, 2), (3, 4)}             # Tuples of hashable values are allowed
also_valid = {frozenset({1, 2})}     # A frozenset is hashable
```

- To create an empty set, write `set()`, not `{}`.
- Use `discard()` when an element may be absent; `remove()` raises an error if
  it is absent.
- Do not expect a particular iteration order or the “last” value from `pop()`.
- To display elements in sorted order, use `sorted(my_set)`; this produces a
  list and requires mutually comparable elements.

## Quick reference: all set methods

| Method | What it does |
| --- | --- |
| `add(element)` | Add one element |
| `clear()` | Remove all elements |
| `copy()` | Return a shallow copy |
| `difference(*others)` | Return elements not in the other iterables |
| `difference_update(*others)` | Remove elements found in the other iterables |
| `discard(element)` | Remove an element if present; no error if absent |
| `intersection(*others)` | Return elements shared with all other iterables |
| `intersection_update(*others)` | Keep only elements shared with all other iterables |
| `isdisjoint(other)` | Test whether there are no shared elements |
| `issubset(other)` | Test whether every element is in the other iterable |
| `issuperset(other)` | Test whether every element of the other iterable is present |
| `pop()` | Remove and return an arbitrary element |
| `remove(element)` | Remove an element; raise `KeyError` if absent |
| `symmetric_difference(other)` | Return elements in exactly one of the two sets |
| `symmetric_difference_update(other)` | Replace the set with its symmetric difference |
| `union(*others)` | Return elements from the set and all other iterables |
| `update(*others)` | Add elements from all other iterables |