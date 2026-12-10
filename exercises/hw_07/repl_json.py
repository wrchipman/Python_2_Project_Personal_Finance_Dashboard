"""Homework 7, Assignment 2: exploring the json package."""
import json
import os
import sys

# 1.
print(json.__file__)
# 2.
print(json.__all__)
print(json.__version__)
# 3. The sys.path entry that json.__file__ starts with is the standard library.
print([p for p in sys.path if p and json.__file__.startswith(p + os.sep)])
# 4.
exec('from json import *\nprint(dumps({"a": 1}))')
# 5. A wildcard import brings in only the names in __all__.
try:
    detect_encoding(b"{}")
except NameError as error:
    print("NameError:", error)
# 6. An explicit import is not limited by __all__.
from json import detect_encoding

print(detect_encoding(b"{}"))
# 7. __init__.py imports decoder, so it is already an attribute of json.
# Nothing imports tool, so it exists as a file but is not loaded.
print(hasattr(json, "decoder"), hasattr(json, "tool"))
print(sorted(f for f in os.listdir(os.path.dirname(json.__file__)) if f.endswith(".py")))

# Output, Python 3.10.12:
# /usr/lib/python3.10/json/__init__.py
# ['dump', 'dumps', 'load', 'loads', 'JSONDecoder', 'JSONDecodeError', 'JSONEncoder']
# 2.0.9
# ['/usr/lib/python3.10']
# {"a": 1}
# NameError: name 'detect_encoding' is not defined
# utf-8
# True False
# ['__init__.py', 'decoder.py', 'encoder.py', 'scanner.py', 'tool.py']
