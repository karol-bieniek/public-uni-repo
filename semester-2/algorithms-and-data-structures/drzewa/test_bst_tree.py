import pytest
from Binary_Search_Tree import Binary_Search_Tree
from Node import Node

@pytest.fixture
def empty_bst():
    return Binary_Search_Tree([])

@pytest.fixture
def sample_bst():
    return Binary_Search_Tree([50, 30, 70, 20, 40, 60, 80])

def test_empty_tree(empty_bst):
    assert empty_bst.root is None

def test_single_insert(empty_bst):
    empty_bst.insert(10)
    assert empty_bst.root.value == 10
    assert empty_bst.root.left is None
    assert empty_bst.root.right is None

def test_insert_left(sample_bst):
    sample_bst.insert(10)
    assert sample_bst.root.left.left.left.value == 10

def test_insert_right(sample_bst):
    sample_bst.insert(90)
    assert sample_bst.root.right.right.right.value == 90

def test_search_existing(sample_bst):
    node = sample_bst.search(30)
    assert node.value == 30
    assert node.left.value == 20
    assert node.right.value == 40

def test_search_non_existing(sample_bst):
    assert sample_bst.search(100) is None

def test_find_smallest_right(sample_bst):
    node = sample_bst.search(50)
    smallest = sample_bst.find_smallest_right(node)
    assert smallest.value == 60

def test_find_smallest_right_none(sample_bst):
    node = sample_bst.search(80)
    assert sample_bst.find_smallest_right(node) is None

def test_remove_leaf(sample_bst):
    sample_bst.remove(20)
    assert sample_bst.root.left.left is None
    assert sample_bst.search(20) is None

def test_remove_node_with_one_child():
    bst = Binary_Search_Tree([50, 30, 70, 40])
    bst.remove(30)
    assert bst.root.left.value == 40
    assert bst.root.left.parent.value == 50

def test_remove_node_with_two_children(sample_bst):
    sample_bst.remove(50)
    assert sample_bst.root.value == 60
    assert sample_bst.root.right.left is None
    assert sample_bst.search(50) is None

def test_remove_root_with_one_child():
    bst = Binary_Search_Tree([50, 30])
    bst.remove(50)
    assert bst.root.value == 30
    assert bst.root.parent is None

def test_remove_root_with_two_children(sample_bst):
    sample_bst.remove(50)
    assert sample_bst.root.value == 60
    assert sample_bst.root.left.value == 30
    assert sample_bst.root.right.value == 70

def test_remove_non_existing(sample_bst):
    with pytest.raises(Exception):
        sample_bst.remove(100)

def test_transplant_leaf(sample_bst):
    node = sample_bst.search(20)
    sample_bst.transplant(node, None)
    assert sample_bst.root.left.left is None

def test_transplant_with_child():
    bst = Binary_Search_Tree([50, 30, 70, 40])
    node = bst.search(30)
    replacement = bst.search(40)
    bst.transplant(node, replacement)
    assert bst.root.left.value == 40
    assert bst.root.left.parent.value == 50

def test_transplant_root():
    bst = Binary_Search_Tree([50, 30])
    node = bst.root
    replacement = bst.search(30)
    bst.transplant(node, replacement)
    assert bst.root.value == 30
    assert bst.root.parent is None

def test_tree_structure_after_operations(sample_bst):
    sample_bst.insert(35)
    sample_bst.insert(45)
    sample_bst.remove(30)

    assert sample_bst.root.left.value == 35
    assert sample_bst.root.left.left.value == 20
    assert sample_bst.root.left.right.value == 40
    assert sample_bst.root.left.parent.value == 50

def test_print_method(capsys, sample_bst):
    sample_bst.print()
    captured = capsys.readouterr()
    output = captured.out.split('\n')
    assert "50" in output[3]  # root should be in the middle
    assert "30" in output[5]  # left child
    assert "70" in output[1]  # right child