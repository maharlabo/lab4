import time
import pytest
from algorithms.sorting import bubble_sort
from algorithms.sorting import merge_sort
from algorithms.generators import random_list
from algorithms.generators import random_sorted_list
from algorithms.generators import random_sorted_reverse_list
from algorithms.generators import random_almost_sorted_list
from algorithms.generators import random_duplicates_list
from algorithms.recursion import fibonacci_recursive
from algorithms.recursion import fibonacci_iterative
from algorithms.errors import WrongInputData
from algorithms.errors import EmptyDataStructure
from algorithms.data_structure import Stack

def test_void_bubble_sort():
    arr = []
    bubble_sort(arr)
    assert arr == []

def test_void_merge_sort():
    arr = []
    merge_sort(arr)
    assert arr == []


def test_one_element_bubble_sort():
    arr = random_list(int(time.time() * 1000), 1, -999999, 999999)
    arr_copy = arr.copy()
    bubble_sort(arr)
    assert arr == arr_copy


def test_one_element_merge_sort():
    arr = random_list(int(time.time() * 1000), 1, -999999, 999999)
    arr_copy = arr.copy()
    merge_sort(arr)
    assert arr == arr_copy


def test_sorted_bubble_sort():
    arr = random_sorted_list(int(time.time()*1000), 10, -999999, 999999)
    arr_copy = arr.copy()
    bubble_sort(arr)
    assert arr == arr_copy


def test_sorted_merge_sort():
    arr = random_sorted_list(int(time.time()*1000), 10, -999999, 999999)
    arr_copy = arr.copy()
    merge_sort(arr)
    assert arr == arr_copy

def test_sorted_reverse_bubble_sort():
    arr = random_sorted_reverse_list(int(time.time()*1000), 10, -999999, 999999)
    arr_copy = arr.copy()
    bubble_sort(arr, key=lambda x: -x)
    assert arr == arr_copy


def test_sorted_reverse_merge_sort():
    arr = random_sorted_reverse_list(int(time.time()*1000), 10, -999999, 999999)
    arr_copy = arr.copy()
    merge_sort(arr, key=lambda x: -x)
    assert arr == arr_copy

def test_dublicates_bubble_sort():
    arr = random_duplicates_list(int(time.time()*1000), 10, -999999, 999999)
    arr_copy = arr.copy()
    bubble_sort(arr)
    assert arr == sorted(arr_copy)


def test_dublicates_merge_sort():
    arr = random_duplicates_list(int(time.time()*1000), 10, -999999, 999999)
    arr_copy = arr.copy()
    merge_sort(arr)
    assert arr == sorted(arr_copy)

def test_fibonacci_recursive():
    assert fibonacci_recursive(100) == 573147844013817084101

def test_fibonacci_iterative():
    assert fibonacci_iterative(100) == 573147844013817084101

def test_fibonacci_recursive_below_zero():
    with pytest.raises(WrongInputData) as e:
        fibonacci_recursive(-1)
    assert str(e.value) == "Below zero"

def test_fibonacci_recursion_limit():
    with pytest.raises(WrongInputData) as e:
        fibonacci_recursive(1000)
    assert str(e.value) == "Recursion limit"


def test_fibonacci_iterative_below_zero():
    with pytest.raises(WrongInputData) as e:
        fibonacci_iterative(-1)
    assert str(e.value) == "Below zero"

def test_random_list_seed():
    arr1 = random_list(345, 70, -99, 99)
    arr2 = random_list(345, 70, -99, 99)
    assert arr1 == arr2

def test_random_sorted_list_seed():
    arr1 = random_sorted_list(345, 70, -99, 99)
    arr2 = random_sorted_list(345, 70, -99, 99)
    assert arr1 == arr2

def test_random_sorted_reverse_list_seed():
    arr1 = random_sorted_reverse_list(345, 70, -99, 99)
    arr2 = random_sorted_reverse_list(345, 70, -99, 99)
    assert arr1 == arr2

def test_random_almost_sorted_list_seed():
    arr1 = random_almost_sorted_list(345, 70, -99, 99)
    arr2 = random_almost_sorted_list(345, 70, -99, 99)
    assert arr1 == arr2

def test_random_duplicates_list_seed():
    arr1 = random_duplicates_list(345, 70, -99, 99)
    arr2 = random_duplicates_list(345, 70, -99, 99)
    assert arr1 == arr2

def test_empty_data_structure():
    st = Stack()
    with pytest.raises(EmptyDataStructure) as e:
        st.pop()
    assert str(e.value) == "Stack is empty"

def test_bubble_sort_stability():
    arr = [(1, 'a'), (1, 'b'), (1, '3')]
    bubble_sort(arr, key=lambda x: x[0])
    assert arr == [(1, 'a'), (1, 'b'), (1, '3')]

def test_merge_sort_stability():
    arr = [(1, 'a'), (1, 'b'), (1, '3')]
    merge_sort(arr, key=lambda x: x[0])
    assert arr == [(1, 'a'), (1, 'b'), (1, '3')]
