class Node():
    def __init__(self, value: int):
        self.left : Node = None
        self.right : Node = None
        self.parent : Node = None
        self.value : int = value
        self.balance_factor: int = None
        self.height: int = 1


    def update(self) -> None:
        left_height = self.left.height if self.left else 0
        right_height = self.right.height if self.right else 0
        self.height = 1 + max(left_height, right_height)
        self.balance_factor = left_height - right_height
