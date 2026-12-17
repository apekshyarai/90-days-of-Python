DAY 53

contextlib and @contextmanager: Python can create a context manager using a function instead of creating a class with:

__enter__()
__exit__()

We import: 
from contextlib import contextmanager

Then use:
@contextmanager

contextlib = a Python module that provides tools for working with context managers.

Basic structure:
from contextlib import contextmanager

@contextmanager
def example():    
	print("Entering")    

	yield    

	print("Leaving")

with example():
    print("Inside")


Output:
Entering
Inside
Leaving


yield
→ pauses and gives control to the with block

yield value
→ sends that value to the variable after "as"


try and finally
from contextlib import contextmanager

@contextmanager
def resource():
    print("Setup")

    try:
        yield
    finally:
        print("Cleanup")

finally
→ runs whether an error happens or not


Class method vs @contextmanager

CLASS CONTEXT MANAGER
class Example:

    def __enter__(self):
        ...

    def __exit__(self, ...):
        ...


FUNCTION CONTEXT MANAGER
from contextlib import contextmanager

@contextmanager
def example():

    # setup

    yield

    # cleanup