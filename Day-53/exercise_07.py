
from contextlib import contextmanager 

@contextmanager 
def numbers():
    values=[1,2,3]

    yield values

    print("Finished")

with numbers() as value: 
    value.append(4)
    print(value)