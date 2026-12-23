"""Small exercise checker. Each notebook supplies its own expected result."""
from math import isclose
from numbers import Number

import pandas as pd


def check(actual, expected, hint):
    if actual is None:
        print("Your turn. Write your answer where you see None. Run that box, then run this check again.")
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
        if isinstance(expected, pd.DataFrame):
            print(f"Look for a table with {len(expected):,} rows and {len(expected.columns)} columns.")
        elif isinstance(expected, pd.Series):
            print(f"Look for one column with {len(expected):,} entries.")
        elif isinstance(expected, str):
            print("Give one name or code as text.")
        elif isinstance(expected, (list, tuple)):
            print(f"Give {len(expected)} items in the requested order.")
        elif isinstance(expected, bool):
            print("Give a yes or no answer using True or False.")
        elif isinstance(expected, Number):
            print("Give one number. Check which rows you included.")
        if isinstance(expected, (pd.Series, pd.DataFrame)) and isinstance(actual, (pd.Series, pd.DataFrame)):
            if len(actual) != len(expected):
                unit = "row" if len(actual) == 1 else "rows"
                print(f"Your answer has {len(actual):,} {unit}. Check which rows you included.")
            else:
                print("The row count looks right. Check the values, labels and order.")
        return
    print("Correct. Can you explain why this works?")
