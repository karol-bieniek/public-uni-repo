from heap2 import Heap2
from heap5 import Heap5
from heap7 import Heap7

ARRAY = [5, 12, 64, 1, 37, 90, 91, 97]
ARRAY7 = [5, 12, 64, 1, 37, 90, 91, 97, 12, 32, 46, 76, 23, 10]


def test_heap2_create():
    heap = Heap2(ARRAY)
    assert heap.array == [97, 37, 91, 12, 5, 90, 64, 1]

def test_heap2_insert():
    heap = Heap2(ARRAY)
    heap.insert(40)
    assert heap.array == [97, 40, 91, 37, 5, 90, 64, 1, 12]

def test_heap2_extrack_max():
    heap = Heap2(ARRAY)
    max = heap.extract_max()
    assert max == 97
    assert heap.array == [91, 37, 90, 12, 5, 1, 64]


def test_heap5_create():
    heap = Heap5(ARRAY)
    assert heap.array == [97, 91, 64, 1, 37, 90, 5, 12]

def test_heap5_insert():
    heap = Heap5(ARRAY)
    heap.insert(95)
    assert heap.array == [97, 95, 64, 1, 37, 90, 5, 12, 91]


def test_heap5_extrack_max():
    heap = Heap5(ARRAY)
    max = heap.extract_max()
    assert max == 97
    assert heap.array == [91, 12, 64, 1, 37, 90, 5]



def test_heap7_create():
    heap = Heap7(ARRAY7)
    assert heap.array == [97, 76, 64, 1, 37, 90, 91, 5, 12, 32, 46, 12, 23, 10]



def test_heap7_insert():
    heap = Heap7(ARRAY7)
    heap.insert(95)
    assert heap.array == [97, 95, 64, 1, 37, 90, 91, 5, 12, 32, 46, 12, 23, 10, 76]


def test_heap7_extrack_max():
    heap = Heap7(ARRAY7)
    max = heap.extract_max()
    assert max == 97
    assert heap.array == [91, 76, 64, 1, 37, 90, 10, 5, 12, 32, 46, 12, 23]





