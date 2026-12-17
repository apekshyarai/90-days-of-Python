
from contextlib import contextmanager

@contextmanager
def example():
    print("Entering")

    yield

    print("Leaving")

with example():
    print("Inside")