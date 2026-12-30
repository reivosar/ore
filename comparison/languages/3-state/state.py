from threading import Lock


class Counter:
    def __init__(self):
        self.total = 0
        self.lock = Lock()

    def add(self, n):
        with self.lock:
            self.total += n
            return self.total


counter = Counter()
print(counter.add(3))
print(counter.add(3))
