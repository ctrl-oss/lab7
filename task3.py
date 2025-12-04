import time
import sys

class timer:
    def __init__(self, name, file=None):
        self.name = name
        self.file = file or sys.stdout

    def __enter__(self):
        self.start_time = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        elapsed = time.perf_counter() - self.start_time
        print(f"[{self.name}] took {elapsed * 1000:.1f} ms", file=self.file)
        return False  # Не подавлять исключения

with timer("Sleeping"):
    time.sleep(0.1)

with timer("Test", file=sys.stderr):
    x = sum(range(100000))

