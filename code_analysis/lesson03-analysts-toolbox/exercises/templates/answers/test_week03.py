"""P3 and E3.3 — property-based tests with Hypothesis.

Run from the course folder:
    python -m pytest my-labkit/answers/test_week03.py

A *property* is a statement that should be true for **every** valid input.
Hypothesis generates many inputs; if one breaks the property, it shrinks it to the
simplest failing example and shows it ("Falsifying example" / "Failing test case").
"""
import sys
from pathlib import Path

from hypothesis import given, strategies as st

COURSE = Path(__file__).resolve().parents[2]                 # my-labkit/answers/ -> course folder
sys.path.insert(0, str(COURSE / "corpus" / "snippets"))
sys.path.insert(0, str(COURSE / "corpus" / "examples"))

from S00 import greet                                         # noqa: E402
from S04 import Book                                          # noqa: E402
from S10 import Product                                       # noqa: E402
from S12 import PriceCalculator                               # noqa: E402


# ---------------------------------------------------------------------------
# Example (X000): S00 — complete, run it first.
# Property: the greeting starts with "Hello, " and contains the name.
# ---------------------------------------------------------------------------
@given(st.text())
def test_s00_greeting(name):
    result = greet(name)
    assert result.startswith("Hello, ")
    assert name in result


# ---------------------------------------------------------------------------
# P3 (guided): S04 — Book.average_rating()
# Property idea: the average of valid ratings lies between 1 and 5.
# Valid ratings are whole numbers 1-5 (add_rating() refuses others).
# ---------------------------------------------------------------------------
@given(st.lists(st.integers(min_value=1, max_value=5), max_size=20))
def test_s04_average_between_1_and_5(ratings):
    book = Book("978-0000000000", "Some title")
    for stars in ratings:
        book.add_rating(stars)
    # TODO: compute the average with book.average_rating() and assert that 1 <= average <= 5
    ...


# ---------------------------------------------------------------------------
# P3: S10 — Product.discounted_price(percent)
# Property idea: a discounted price is never negative.
# YOU decide which prices and percentages are valid input — and write why in answers_week03.md.
# ---------------------------------------------------------------------------
# TODO: write test_s10_price_not_negative with @given(...)


# ---------------------------------------------------------------------------
# E3.3: S12 — PriceCalculator.final_price(price, percent, member)
# Property idea: the final price is never negative.
# ---------------------------------------------------------------------------
# TODO: write test_s12_final_price_not_negative with @given(...)
