"""Advanced math functions inside the package."""

import math


def power(base, exp):
    """Return base raised to exp."""
    return base ** exp


def square_root(number):
    """Return square root for non-negative numbers, else None."""
    if number < 0:
        return None
    return math.sqrt(number)
