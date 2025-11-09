def fib(n):
    if n == 0 or n == 1: 
        return n
    else:
        return fib(n-1) + fib(n-2)

def memo(f):
    cache = {}
    def memoized(n):
        if n not in cache:
            cache[n] = f(n)
        return cache[n]
    return memoized