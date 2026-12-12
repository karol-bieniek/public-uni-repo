from Binary_Search_Tree import Binary_Search_Tree
from Node import Node


class AVL_Tree(Binary_Search_Tree):
    def __init__(self, array: list):
        self.root = None
        for element in array:
            self.insert(element)

    def remove(self, element: int):
        raise(NotImplementedError)

    def measure_remove_time(self, array):
        raise(NotImplementedError)


    def left_rotate(self, node: Node) -> None:
        B = node.right
        if B is None:
            return None # nie da się wykonać rotacji bez prawego dziecka

        Y = B.left

        # Rotacja
        B.left = node
        node.right = Y

        # aktualizacja rodziców
        B.parent = node.parent
        if node.parent is None:
            self.root = B
        elif node == node.parent.left:
            node.parent.left = B
        else:
            node.parent.right = B

        node.parent = B
        if Y:
            Y.parent = node

        # aktualizacja wysokości
        node.update()
        # B.update()

        return B


    def right_rotate(self, node: Node) -> None:
        B = node.left
        if B is None:
            return node # nie da się wykonać rotacji bez prawego dziecka

        Y = B.right

        # Rotacja
        B.right = node
        node.left = Y

        # aktualizacja rodziców
        B.parent = node.parent
        if node.parent is None:
            self.root = B
        elif node == node.parent.left:
            node.parent.left = B
        else:
            node.parent.right = B

        node.parent = B
        if Y:
            Y.parent = node

        # Aktualizacja wysokości
        node.update()
        # B.update()

        return B


    def rebalance(self, node: Node) -> None:
        while node:
            node.update()
            if node.balance_factor > 1:
                if node.left and node.left.balance_factor < 0:
                   self.left_rotate(node.left)
                node = self.right_rotate(node)
            elif node.balance_factor < -1:
                if node.right and node.right.balance_factor > 0:
                    self.right_rotate(node.right)
                node = self.left_rotate(node)
            else:
                node = node.parent


    def insert(self, element: int) -> None:
        node = Node(element)

        current_node = self.root
        parent = None

        # szukamy rodzica nowego węzła
        while current_node:
            parent = current_node
            if node.value >= current_node.value:
                current_node = current_node.right
            else:
                current_node = current_node.left
        node.parent = parent

        # znajac rodzica wybieramy odpowiedzią pozycje
        if parent == None:
            self.root = node
        elif node.value < parent.value:
            parent.left = node
        else:
            parent.right = node

        # poprawka na drzewa avl
        self.rebalance(node)






