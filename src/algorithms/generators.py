from random import Random
from algorithms.sorting import merge_sort

def random_list(seed: int, n: int, a: int, b: int) -> list[int]:
    rand = Random(seed)
    return [rand.randint(a, b) for i in range(n)]

def random_sorted_list(seed: int, n: int, a: int, b: int, *, key = lambda x: x) -> list[int]:
    res = random_list(seed, n, a, b)
    merge_sort(res, key=key)
    return res

def random_sorted_reverse_list(seed: int, n: int, a: int, b: int, *, key=lambda x: x) -> list[int]:
    res = random_list(seed, n, a, b)
    merge_sort(res, key=lambda x: -key(x))
    return res

def random_almost_sorted_list(seed: int, n: int, a: int, b: int, *, key = lambda x: x) -> list[int]:
    res = random_sorted_list(seed, n, a, b, key=key)
    rand = Random(seed)
    ind = rand.randint(0, n-1)
    while  res[ind] == res[ind+1] and res[0] != res[-1]:
        ind = rand.randint(0, n - 1)
    res[ind], res[ind+1] = res[ind+1], res[ind]
    return res

def random_duplicates_list(seed: int, n: int, a: int, b: int) -> list[int]:
    rand = Random(seed)
    uniq = [rand.randint(a, b) for i in range((n+3)//4)]
    return [uniq[rand.randint(0, len(uniq)-1)] for i in range(n)]
