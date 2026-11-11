from contextlib import contextmanager
from time import perf_counter, sleep


class cm_timer_1:
    def __enter__(self):
        self.start = perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        elapsed = perf_counter() - self.start
        print(f"time: {elapsed:.1f}")


@contextmanager
def cm_timer_2():
    start = perf_counter()
    try:
        yield
    finally:
        elapsed = perf_counter() - start
        print(f"time: {elapsed:.1f}")


if __name__ == "__main__":
    with cm_timer_1():
        sleep(5.5)

    with cm_timer_2():
        sleep(0.5)
