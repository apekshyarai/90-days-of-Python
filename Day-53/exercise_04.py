
from contextlib import contextmanager 

@contextmanager 
def greeting(name):
    print("Starting")

    yield name

    print("Finished")

with greeting("Apekshya") as name :
    print(name)