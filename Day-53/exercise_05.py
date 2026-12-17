
from contextlib import contextmanager

@contextmanager 
def connection():
    print("Connected")

    try:
        yield 
    finally:
        print("Disconnected")

with connection():
    print("Using connection")