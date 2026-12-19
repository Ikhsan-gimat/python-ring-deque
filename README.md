# A fixed-capacity deque in Python

**Academic project · Data structures** · Completed exercise with regression tests

This semester assignment implements a double-ended queue on a single preallocated
Python list. The challenge is to move either end in constant time without
shifting the remaining elements. The implementation and the original tests
are preserved in the Git history. The current version adds boundary checks
and comparisons with the standard library.

## Try it

From the repository root, use Python 3.11 or later. No runtime packages are required.

```python
from main import Deque

queue = Deque(4)
queue.push_front("A")
queue.push_back("B")
queue.push_back("C")
print(queue.to_list())  # ['A', 'B', 'C']
print(queue.pop_back())  # C
```

## How wraparound works

Just before the pop, the physical order and the logical order differ.

```text
index        0     1     2     3
storage    [ B ] [ C ] [ · ] [ A ]
                         ↑     ↑
                       rear  front

read order   3 → 0 → 1
```

In [main.py](main.py), `front` points to the first item and `rear` is the next
back insertion slot. Both wrap modulo capacity. A count distinguishes an
empty buffer from a full one when the indices coincide.

| Operation | Behaviour | Time |
|---|---|---|
| push_front / push_back | A full queue prints a warning and keeps all items | O(1) |
| pop_front / pop_back | Remove an item and clear its slot, or return None if empty | O(1) |
| peek_front / peek_back | Read without removing, or return None | O(1) |
| size / is_empty / is_full | Inspect the count | O(1) |
| to_list | Copy items in logical order | O(n) |

Storage is O(capacity). Capacity must be a positive integer. If you store
`None`, use `is_empty()` to distinguish an empty read from a stored value.

## Verify

```bash
python3 -m venv .venv
.venv/bin/python -m pip install pytest
.venv/bin/python -m pytest -q
```

[test_deque.py](test_deque.py) exercises both ends, invalid capacities,
overflow and empty reads. Four seeded runs compare 1,000 operations each
against `collections.deque`. Overflow is checked separately because the two
containers use different policies.
