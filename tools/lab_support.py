"""Small exercise checker. Each notebook supplies its own expected result."""
from math import isclose
from numbers import Number

import pandas as pd


def check(actual, expected, hint):
    if actual is None:
        print("Your turn. Replace None in the exercise above, run it, then run this check.")
        return
    try:
        if isinstance(expected, pd.DataFrame):
            pd.testing.assert_frame_equal(actual, expected, check_dtype=False,
                                          check_names=False, check_index_type=False)
        elif isinstance(expected, pd.Series):
            pd.testing.assert_series_equal(actual, expected, check_dtype=False,
                                           check_names=False, check_index_type=False)
        elif isinstance(expected, Number):
            if not isinstance(actual, Number) or not isclose(actual, expected, rel_tol=1e-7):
                raise AssertionError
        elif type(actual) is not type(expected) or actual != expected:
            raise AssertionError
    except (AssertionError, ValueError, TypeError, AttributeError):
        print("Try again.", hint)
        print("Expected result type", type(expected).__name__, "| Your type", type(actual).__name__)
        if isinstance(expected, (pd.Series, pd.DataFrame)):
            print("Expected shape", expected.shape, "| Your shape", getattr(actual, "shape", None))
            print("Check row labels, order and column labels too.")
        return
    print("Correct. Can you explain why this works?")
