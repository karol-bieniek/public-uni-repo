from Node import Node
import time
import gc

class Binary_Search_Tree():
    def __init__(self, array: list):
        self.root = None
        for element in array:
            self.insert(element)


    def print(self, node: Node = None, prefix: str = "", is_left: bool = True) -> None:
        if node is None:
            node = self.root
        if node.right:
            self.print(node.right, prefix + ("│   " if is_left else "    "), False)
        print(prefix + ("└── " if is_left else "┌── ") + str(node.value))
        if node.left:
            self.print(node.left, prefix + ("    " if is_left else "│   "), True)


    def insert(self, elememt: int) -> None:
        node = Node(elememt)
        current_node = self.root
        parent = None

        # szykamy rodzica nowego węzła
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


    def search(self, element: int) -> Node:
        current_node = self.root

        # Dopóki mamy jakiś węzeł to szukamy naszego elementu
        while current_node:
            if element == current_node.value:
                return current_node
            elif element < current_node.value:
                current_node = current_node.left
            else:
                current_node = current_node.right
        return None


    def find_smallest_right(self, node: Node) -> Node:
        if node.right is None:
            return None

        node = node.right
        while node.left:
            node = node.left
        return node


    def transplant(self, deleted: Node, change: Node):
        # ustawiamy wskaźniki tak że omijamy node deleted
        if deleted.parent is None:
            self.root = change
        elif deleted == deleted.parent.left:
            deleted.parent.left = change
        else:
            deleted.parent.right = change
        if change:
            change.parent = deleted.parent



    def remove(self, element: int):
        node = self.search(element)
        if node is None:
            raise Exception(f"This element({element}) is not in tree")

        # Gdy jest 1 lub 0 dzieci
        if node.left is None:
            self.transplant(node, node.right)

        elif node.right is None:
            self.transplant(node, node.left)

        # Gdy są 2 dzieci
        else:
            successor = self.find_smallest_right(node)
            if successor.parent != node:
                self.transplant(successor, successor.right)
                successor.right = node.right
                if successor.right:
                    successor.right.parent = successor

            # "omijamy node" oraz podłączamy lewych dzieci
            self.transplant(node, successor)
            successor.left = node.left
            if successor.left:
                successor.left.parent = successor


    def measure_insert_time(self, array):
        gc_old = gc.isenabled()
        gc.disable()
        start = time.process_time()

        for element in array:
            self.insert(element)

        stop = time.process_time()
        if gc_old:
            gc.enable()

        self.root = None
        return stop - start


    def measure_search_time(self, array):
        gc_old = gc.isenabled()
        gc.disable()
        start = time.process_time()

        for element in array:
            self.search(element)

        stop = time.process_time()
        if gc_old:
            gc.enable()

        return stop - start
