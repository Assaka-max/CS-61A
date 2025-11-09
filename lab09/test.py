from operator import add, mul
def reduce(f, s, initial):
    """
    >>> reduce(mul, [2, 4, 8], 1)
    64
    """
    
    for x in s:
        initial = f(initial, x)
    return initial

def reduce2(f, s, initial):
    """
    >>> reduce2(mul, [2, 4, 8], 1)
    64
    """
    if not s:
        return initial
    else:
        first, rest = s[0], s[1:]
        return reduce2(f, rest, f(first,initial))