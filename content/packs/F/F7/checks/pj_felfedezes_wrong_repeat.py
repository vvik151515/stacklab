folder.write(
    "kiserlet.py",
    """
from itertools import pairwise

print("szokásos | várt: [(1, 2), (2, 3)] | kapott:", list(pairwise([1, 2, 3])))
print("szokásos | várt: [(1, 2), (2, 3)] | kapott:", list(pairwise([1, 2, 3])))
print("egy elem | várt: hiba | kapott:", list(pairwise([1])))
print("szöveg | várt: [('a', 'b')] | kapott:", list(pairwise("ab")))
""",
)
folder.write(
    "jegyzet.md",
    """
# itertools.pairwise

## Forrás
https://docs.python.org/3.12/library/itertools.html#itertools.pairwise

## Szignatúra
`itertools.pairwise(iterable)`: egy kötelező argumentum.

## Mire jó
Szomszédos mérések különbségéhez.

## Ami meglepett
Egyetlen elemnél nem hiba, hanem üres eredmény.
""",
)
