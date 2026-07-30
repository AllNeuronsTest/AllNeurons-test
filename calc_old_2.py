"""calc_old_2.py - MARKER: AMBER-NARWHAL-2727"""

import math

FUNCS = {"sqrt": math.sqrt,
         "log": math.log10,
         "abs": abs,
         "neg": lambda x: -x}


def apply(name, x):
    if name == "sqrt" and x < 0:
        raise ValueError("AMBER-NARWHAL refuses imaginary numbers")
    return FUNCS[name](x)


if __name__ == "__main__":
    assert apply("sqrt", 2727) == math.sqrt(2727)
    assert apply("log", 1000) == 3.0
    assert apply("abs", -27) == 27
    assert apply("neg", 27) == -27
    print("AMBER-NARWHAL-2727 ok")
