from Binary_Search_Tree import Binary_Search_Tree
from AVL_Tree import AVL_Tree

from plotter import creation_graph, search_graph, remove_graph


array = [37, 12, 85, 6, 49, 58, 92, 24, 73, 19, 44, 67, 3, 88, 30]
avl = AVL_Tree(array)
bst = Binary_Search_Tree(array)

bst.print()
print('----------------------------------------------')
avl.print()


# creation_graph(11000, True)
# search_graph(11000, True)
# remove_graph(11000, True)
