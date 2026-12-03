[← Back to Main Notes](../README.md)

# Python Generators — Study Notes

> Understanding lazy evaluation, `yield`, `next()`, and memory-efficient iteration.

---

## Files in This Section

- [gen.py](./gen.py) — Basic generator function using `yield` and `next()`
- Related example: [`count_vowels` in dev_trust_interview.py](../dev_trust_interview.py) (uses a generator expression `sum(1 for char in s if char in vowels)`)

---

## Key Takeaways for Revision

| Concept | `return` (Normal Function) | `yield` (Generator Function) |
| :--- | :--- | :--- |
| **Execution** | Terminates the function | Pauses and saves local state |
| **Memory** | Builds full result (e.g., list) in memory | Produces one item at a time ($O(1)$ space) |
| **Retrieval** | Returns value once | Use `next(gen)` or `for item in gen:` |
| **Exhaustion** | N/A | Raises `StopIteration` when finished |

### Quick Example
```python
def evens(limit: int):
    for i in range(1, limit):
        yield i * 2

g = evens(10)
print(next(g))  # 2
print(next(g))  # 4
```
