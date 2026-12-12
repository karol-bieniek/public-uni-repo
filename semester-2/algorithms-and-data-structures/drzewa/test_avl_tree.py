import pytest
from AVL_Tree import AVL_Tree
from Node import Node

@pytest.fixture
def empty_avl():
    return AVL_Tree([])

@pytest.fixture
def sample_avl():
    return AVL_Tree([10, 20, 5, 15, 30])

def test_empty_tree(empty_avl):
    assert empty_avl.root is None

def test_single_insert(empty_avl):
    empty_avl.insert(10)
    assert empty_avl.root.value == 10
    assert empty_avl.root.balance_factor == 0

def test_insert_balance_left(sample_avl):
    sample_avl.insert(3)
    assert sample_avl.root.left.left.value == 3
    assert abs(sample_avl.root.balance_factor) <= 1


def test_left_rotation():
    avl = AVL_Tree([10, 20, 30])
    assert avl.root.value == 20
    assert avl.root.left.value == 10
    assert avl.root.right.value == 30
    assert avl.root.balance_factor == 0

def test_right_rotation():
    avl = AVL_Tree([30, 20, 10])
    assert avl.root.value == 20
    assert avl.root.left.value == 10
    assert avl.root.right.value == 30
    assert avl.root.balance_factor == 0

def test_left_right_rotation():
    avl = AVL_Tree([30, 10, 20])
    assert avl.root.value == 20
    assert avl.root.left.value == 10
    assert avl.root.right.value == 30
    assert avl.root.balance_factor == 0

def test_right_left_rotation():
    avl = AVL_Tree([10, 30, 20])
    assert avl.root.value == 20
    assert avl.root.left.value == 10
    assert avl.root.right.value == 30
    assert avl.root.balance_factor == 0

def test_balance_factors(sample_avl):
    assert abs(sample_avl.root.balance_factor) <= 1
    if sample_avl.root.left:
        assert abs(sample_avl.root.left.balance_factor) <= 1
    if sample_avl.root.right:
        assert abs(sample_avl.root.right.balance_factor) <= 1

def test_rotation_parent_links():
    avl = AVL_Tree([10, 20, 30])
    assert avl.root.parent is None
    assert avl.root.left.parent == avl.root
    assert avl.root.right.parent == avl.root

def test_complex_insert_sequence():
    avl = AVL_Tree([41, 20, 65, 11, 29, 50, 26])
    assert avl.root.value == 41
    assert avl.root.left.value == 20
    assert avl.root.right.value == 65
    assert avl.root.left.left.value == 11
    assert avl.root.left.right.value == 29
    assert avl.root.right.left.value == 50
    assert avl.root.left.right.left.value == 26


