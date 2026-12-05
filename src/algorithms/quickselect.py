def quickselect(arr: list, k, a: int = 0, b:int = -1, *, key = lambda x: x):
    if b == -1:
        b = len(arr)-1
        arr = arr.copy()
    if a >= b:
        return arr[a]
    mid = (a+b)//2
    left = a
    right = b
    mid_el = arr[mid]
    while True:
        while key(arr[left]) < key(mid_el):
            left += 1
        while key(arr[right]) > key(mid_el):
            right -= 1
        if left >= right:
            break
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    if k <= right:
        return quickselect(arr, k, a, right, key=key)
    return quickselect(arr, k, right+1, b, key=key)
