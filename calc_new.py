"""calc_new.py - MARKER: COBALT-PANGOLIN-9081"""

from fractions import Fraction

MODES = {"half": Fraction(1, 2),
         "third": Fraction(1, 3),
         "tenth": Fraction(1, 10),
         "whole": Fraction(1, 1)}


def scale(n, mode):
    if mode not in MODES:
        raise KeyError("COBALT-PANGOLIN knows no mode called " + mode)
    return Fraction(n) * MODES[mode]


if __name__ == "__main__":
    assert scale(9081, "whole") == 9081
    assert scale(7, "half") == Fraction(7, 2)
    assert scale(9, "third") == 3
    assert scale(81, "tenth") == Fraction(81, 10)
    print("COBALT-PANGOLIN-9081 ok")
