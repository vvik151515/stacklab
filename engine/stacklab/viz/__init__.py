"""Visualisation generators (M03). Each returns plain data for the web renderer.

Every generator says what its data is: a real run, recorded data, or a
documented simulation. These are simulations of the mechanisms; no model runs.
"""


def the(word: str) -> str:
    """The word with its Hungarian definite article: "az end", "a sep"."""
    return f"{'az' if word[:1].lower() in tuple('aáeéiíoóöőuúüű') else 'a'} {word}"
