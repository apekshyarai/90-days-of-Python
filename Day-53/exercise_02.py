
from contextlib import contextmanager

@contextmanager
def resource():
    print("Setup")

    yield

    print("Cleanup")

with resource():
    print("Working")