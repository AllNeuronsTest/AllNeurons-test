"""calc_old.py - MARKER: PURPLE-WOMBAT-1410"""

OPS = {"+": lambda a, b: a + b,
       "-": lambda a, b: a - b,
       "*": lambda a, b: a * b,
       "/": lambda a, b: a / b}


def calc(a, op, b):
    if op == "/" and b == 0:
        raise ZeroDivisionError("PURPLE-WOMBAT says: no dividing by zero")
    return OPS[op](a, b)


if __name__ == "__main__":
    assert calc(14, "+", 10) == 24
    assert calc(1410, "-", 410) == 1000
    assert calc(7, "*", 6) == 42
    assert calc(9, "/", 2) == 4.5
    print("PURPLE-WOMBAT-1410 ok")
