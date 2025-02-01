from fastapi import Depends
from typing import Annotated

X=Annotated[int,"this is a number"]

def process_number(value: X):  # Equivalent to process_number(value: int)
    return value * 2

print(process_number(10))  # ✅ Output: 20
print(process_number("hello"))