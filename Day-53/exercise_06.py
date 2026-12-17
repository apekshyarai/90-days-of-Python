
from contextlib import contextmanager 

@contextmanager 
def counter(start):
    print("Counter started")

    try:
        yield start
    finally: 
        print("Counter finished")

with counter(10) as number:
    print(number)

    

    