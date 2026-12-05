def bubble_sort(arr: list[int], *, key = lambda x: x) -> None:
    for i in range(len(arr)):
        is_changed = False
        for j in range(len(arr)-i-1):
            if key(arr[j]) > key(arr[j+1]):
                arr[j], arr[j+1] = arr[j+1], arr[j]
                is_changed = True
        if not is_changed:
            break

def merge_sort(arr: list, a:int = 0, b:int = -1, *, key = lambda x: x) -> None:
    if len(arr) == 0:
        return
    if b == -1:
        b = len(arr)-1
    if a == b:
        return
    if b-a == 1:
        if key(arr[b]) < key(arr[a]):
            arr[a], arr[b] = arr[b], arr[a]
        return
    mid = (a+b)//2
    merge_sort(arr, a, mid, key=key)
    merge_sort(arr, mid+1, b, key=key)
    c1 = a
    c2 = mid+1
    merged_arr = []
    for i in range(b-a+1):
        if c2 > b or c1 <= mid and key(arr[c1]) <= key(arr[c2]):
            merged_arr.append(arr[c1])
            c1 += 1
        else:
            merged_arr.append(arr[c2])
            c2 += 1
    arr[a: b+1] = merged_arr
