import time
from algorithms.sorting import bubble_sort
from algorithms.sorting import merge_sort
from algorithms.generators import random_list
from algorithms.generators import random_sorted_list
from algorithms.generators import random_sorted_reverse_list
from algorithms.generators import random_almost_sorted_list
from algorithms.generators import random_duplicates_list

def check_bubble_sort(n: int, generator):
    arr = generator(int(time.time()*1000), n, -9999999, 9999999)
    start = time.perf_counter()
    bubble_sort(arr)
    return time.perf_counter()-start

def check_merge_sort(n: int, generator):
    arr = generator(int(time.time()*1000), n, -9999999, 9999999)
    start = time.perf_counter()
    merge_sort(arr)
    return time.perf_counter()-start


def check_bubble_sort_n(n: int) -> tuple:
    res = []
    res.append(check_bubble_sort(n, random_list))
    res.append(check_bubble_sort(n, random_sorted_list))
    res.append(check_bubble_sort(n, random_sorted_reverse_list))
    res.append(check_bubble_sort(n, random_almost_sorted_list))
    res.append(check_bubble_sort(n, random_duplicates_list))
    return (min(res), max(res), sum(res)/5)

def check_merge_sort_n(n: int) -> tuple:
    res = []
    res.append(check_merge_sort(n, random_list))
    res.append(check_merge_sort(n, random_sorted_list))
    res.append(check_merge_sort(n, random_sorted_reverse_list))
    res.append(check_merge_sort(n, random_almost_sorted_list))
    res.append(check_merge_sort(n, random_duplicates_list))
    return (min(res), max(res), sum(res) / 5)



def start_benchmark():
    with open("report.csv", "w") as f:
        f.write("number,algorithm,size,complexity,min_time,max_time,mid_time,growth,expected_growth\n")

        test1 = check_bubble_sort_n(100)
        f.write(f"1,bubble sort,100,O(n^2),{test1[0]},{test1[1]},{test1[2]},-,-\n")
        test2 = check_bubble_sort_n(1000)
        f.write(f"2,bubble sort,1000,O(n^2),{test2[0]},{test2[1]},{test2[2]},{test2[2]/test1[2]},100\n")
        test3 = check_bubble_sort_n(10000)
        f.write(f"3,bubble sort,10000,O(n^2),{test3[0]},{test3[1]},{test3[2]},{test3[2] / test2[2]},100\n")

        test4 = check_merge_sort_n(100)
        f.write(f"4,merge sort,100,O(nlogn),{test4[0]},{test4[1]},{test4[2]},-,-\n")
        test5 = check_merge_sort_n(1000)
        f.write(f"5,merge sort,1000,O(nlogn),{test5[0]},{test5[1]},{test5[2]},{test5[2] / test4[2]},15\n")
        test6 = check_merge_sort_n(10000)
        f.write(f"6,merge sort,10000,O(nlogn),{test6[0]},{test6[1]},{test6[2]},{test6[2] / test5[2]},13.333\n")


if __name__ == "__main__":
    start_benchmark()
