from algorithms.errors import WrongInputData
from functools import lru_cache

@lru_cache(1000)
def fibonacci_recursive(n: int) -> int:
    if n < 0:
        raise WrongInputData("Below zero")
    if n >= 1000:
        raise WrongInputData("Recursion limit")
    if n <= 1:
        return 1
    return fibonacci_recursive(n-1)+fibonacci_recursive(n-2)

def fibonacci_iterative(n: int) -> int:
    if n < 0:
        raise WrongInputData("Below zero")
    if n <= 1:
        return 1
    n1 = 1
    n2 = 1
    n_res = 2
    for i in range(2, n):
        n1 = n2
        n2 = n_res
        n_res = n1+n2
    return n_res
