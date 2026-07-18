# Python Memory & Object Model

## 1. Variables vs Objects

In Python, variables do not store values directly. Instead, they store references to objects in memory.

Example:

```python
x = 10
y = x
```

Here:

- `10` is an object.
- `x` refers to the object.
- `y` also refers to the same object.

---

## 2. Object Identity (`id()`)

Every object has a unique identity.

Example:

```python
x = 10
print(id(x))
```

The `id()` function returns the memory identity of an object.

Example:

```python
a = [1, 2]
b = a

print(id(a))
print(id(b))
```

Both variables have the same identity because they reference the same object.

---

## 3. Mutable vs Immutable Objects

### Immutable Objects

Cannot be changed after creation.

Examples:

- int
- float
- bool
- str
- tuple

Example:

```python
x = 5
x = x + 1
```

A new object is created.

### Mutable Objects

Can be modified after creation.

Examples:

- list
- dict
- set

Example:

```python
numbers = [1, 2, 3]
numbers.append(4)
```

The same object is modified.

---

## 4. Reference Counting

Python keeps track of how many variables reference an object.

Example:

```python
a = [1, 2]
b = a
c = a
```

The list now has three references.

When the reference count becomes zero, Python deletes the object.

---

## 5. Garbage Collection

Python automatically removes unused objects from memory.

It uses:

- Reference Counting
- Garbage Collector (`gc` module)

Example:

```python
import gc

gc.collect()
```

---

## 6. Stack vs Heap Memory

### Stack

Stores:

- Function calls
- Local variables
- Execution frames

### Heap

Stores:

- Objects
- Lists
- Dictionaries
- Strings

Variables on the stack reference objects stored in the heap.

---

## 7. Shallow Copy

Creates a new outer object, but nested objects are shared.

Example:

```python
import copy

a = [[1, 2], [3, 4]]
b = copy.copy(a)

b[0][0] = 100

print(a)
```

The original list changes because nested objects are shared.

---

## 8. Deep Copy

Creates completely independent copies.

Example:

```python
import copy

a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)

b[0][0] = 100

print(a)
```

The original list remains unchanged.

---

## 9. Copy Module

Python provides the `copy` module.

Functions:

```python
copy.copy(obj)
copy.deepcopy(obj)
```

Use:

- `copy()` for shallow copy.
- `deepcopy()` for complete duplication.

---

# Summary

| Concept | Description |
|----------|-------------|
| Variables | References to objects |
| Objects | Stored in heap memory |
| id() | Returns object identity |
| Immutable | Cannot be modified |
| Mutable | Can be modified |
| Reference Counting | Tracks object references |
| Garbage Collection | Removes unused objects |
| Shallow Copy | Copies outer object only |
| Deep Copy | Copies entire object |
| copy Module | Provides copy() and deepcopy() |