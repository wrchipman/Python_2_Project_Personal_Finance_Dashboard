"""Homework 6, Assignment 2: sys.modules and sys.path."""
import sys

# 1. The first entry is this script's folder (an empty string in the REPL);
# the python3.x folders are the standard library.
for entry in sys.path:
    print(repr(entry))

# 2. The first import runs the file and stores the module in sys.modules.
import shelf

print(sys.modules["shelf"].__name__)
print(sys.modules["shelf"].__file__)

# 3. Later imports reuse the stored object, so nothing runs again.
import shelf

print(sys.modules["shelf"] is shelf)
import shelf as sh

print(sh is shelf)

# Output, Python 3.10.12:
# 'exercises/hw_06/imports'
# '/usr/lib/python310.zip'
# '/usr/lib/python3.10'
# '/usr/lib/python3.10/lib-dynload'
# '/usr/local/lib/python3.10/dist-packages'
# '/usr/lib/python3/dist-packages'
# shelf loading
# shelf
# exercises/hw_06/imports/shelf.py
# True
# True
