from bubble_sort import bubble_sort
from insertion_sort import insertion_sort
from selection_sort import selection_sort
from merge_sort import merge_sort
from quick_sort import quick_sort

ARRAY = [5,4,8,1,3,0]


def test_bubble_sort():
    sorted_array = bubble_sort(ARRAY)
    assert sorted_array == [0,1,3,4,5,8]

def test_selection_sort():
    sorted_array = selection_sort(ARRAY)
    assert sorted_array == [0,1,3,4,5,8]

def test_merge_sort():
    sorted_array = merge_sort(ARRAY)
    assert sorted_array == [0,1,3,4,5,8]

def test_insertion_sort():
    sorted_array = insertion_sort(ARRAY)
    assert sorted_array == [0,1,3,4,5,8]

def test_quick_sort():
    sorted_array = quick_sort(ARRAY)
    assert sorted_array == [0,1,3,4,5,8]

