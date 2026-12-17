
from contextlib import contextmanager 

@contextmanager 
def student():
    name = "Apekshya"

    yield name 

with student() as name:
    print(name)