from collections import deque
from random import Random

import pytest

from main import Deque


def test_push_front():
    dq = Deque(4)
    dq.push_front(10)
    assert dq.to_list() == [10]
    assert dq.size() == 1


def test_push_back():
    dq = Deque(4)
    dq.push_back(20)
    assert dq.to_list() == [20]
    assert dq.size() == 1


def test_pop_front():
    dq = Deque(4)
    dq.push_back(10)
    dq.push_back(20)

    value = dq.pop_front()

    assert value == 10
    assert dq.to_list() == [20]
    assert dq.size() == 1


def test_pop_back():
    dq = Deque(4)
    dq.push_back(10)
    dq.push_back(20)

    value = dq.pop_back()

    assert value == 20
    assert dq.to_list() == [10]
    assert dq.size() == 1


def test_peek_front():
    dq = Deque(4)
    dq.push_back(10)
    dq.push_back(20)

    assert dq.peek_front() == 10
    assert dq.to_list() == [10, 20]


def test_peek_back():
    dq = Deque(4)
    dq.push_back(10)
    dq.push_back(20)

    assert dq.peek_back() == 20
    assert dq.to_list() == [10, 20]


def test_is_empty():
    dq = Deque(4)
    assert dq.is_empty() is True

    dq.push_back(1)
    assert dq.is_empty() is False


def test_is_full():
    dq = Deque(2)
    assert dq.is_full() is False

    dq.push_back(1)
    dq.push_back(2)
    assert dq.is_full() is True


def test_size():
    dq = Deque(4)
    assert dq.size() == 0

    dq.push_back(1)
    dq.push_back(2)
    assert dq.size() == 2


def test_to_list():
    dq = Deque(5)
    dq.push_back(10)
    dq.push_back(20)
    dq.push_front(5)

    assert dq.to_list() == [5, 10, 20]


@pytest.mark.parametrize("capacity", [0, -1, True, 2.5])
def test_bad_capacity(capacity):
    with pytest.raises(ValueError):
        Deque(capacity)


def test_empty_operations():
    dq = Deque(1)
    assert dq.peek_front() is dq.peek_back() is None
    assert dq.pop_front() is dq.pop_back() is None
    assert dq.size() == 0


def test_overflow_preserves_contents(capsys):
    dq = Deque(1)
    dq.push_front(0)
    dq.push_front(1)
    dq.push_back(2)
    assert dq.to_list() == [0]
    assert capsys.readouterr().out.splitlines() == ["Deque is full"] * 2


@pytest.mark.parametrize("capacity", [1, 2, 5, 16])
def test_mixed_operations_match_reference(capacity):
    # A bounded collections.deque evicts on overflow, so only push when there is space.
    rng = Random(42)
    reference = deque()
    dq = Deque(capacity)
    for value in range(1000):
        left = rng.choice([True, False])
        if not reference or (len(reference) < capacity and rng.choice([True, False])):
            (dq.push_front if left else dq.push_back)(value)
            (reference.appendleft if left else reference.append)(value)
        elif left:
            assert dq.pop_front() == reference.popleft()
        else:
            assert dq.pop_back() == reference.pop()
        assert dq.to_list() == list(reference)
        assert dq.size() == len(reference)
        assert dq.rear == (dq.front + dq.size()) % capacity
        assert sum(item is not None for item in dq.data) == len(reference)
