"""Fixed-capacity deque built on a circular list."""


class Deque:
    """Reject writes when full and return None on empty reads."""

    def __init__(self, capacity):
        if not isinstance(capacity, int) or isinstance(capacity, bool) or capacity < 1:
            raise ValueError("capacity must be a positive integer")
        self.capacity = capacity
        self.data = [None] * capacity
        self.front = 0  # Index of the first element when non-empty.
        self.rear = 0   # Index of the next back insertion.
        self.count = 0

    def is_empty(self):
        return self.count == 0

    def is_full(self):
        return self.count == self.capacity

    def size(self):
        return self.count

    def push_front(self, value):
        if self.is_full():
            print("Deque is full")
            return
        self.front = (self.front - 1) % self.capacity
        self.data[self.front] = value
        self.count += 1

    def push_back(self, value):
        if self.is_full():
            print("Deque is full")
            return
        self.data[self.rear] = value
        self.rear = (self.rear + 1) % self.capacity
        self.count += 1

    def pop_front(self):
        if self.is_empty():
            return None
        value = self.data[self.front]
        self.data[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.count -= 1
        return value

    def pop_back(self):
        if self.is_empty():
            return None
        self.rear = (self.rear - 1) % self.capacity
        value = self.data[self.rear]
        self.data[self.rear] = None
        self.count -= 1
        return value

    def peek_front(self):
        return None if self.is_empty() else self.data[self.front]

    def peek_back(self):
        return None if self.is_empty() else self.data[(self.rear - 1) % self.capacity]

    def to_list(self):
        return [self.data[(self.front + i) % self.capacity] for i in range(self.count)]
