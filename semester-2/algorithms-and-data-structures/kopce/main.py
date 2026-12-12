from heap2 import Heap2
from heap5 import Heap5
from heap7 import Heap7


def print_heap(heap, k=2, index=0, level=0, prefix=""):
    if index >= len(heap):
        return

    if level == 0:
        print(str(heap[index]))
    else:
        print(prefix + "└── " + str(heap[index]))


    if level > 0:
        child_prefix = prefix + "    "
    else:
        child_prefix = ""

    for i in range(1, k + 1):
        child_index = k * index + i
        if child_index < len(heap):
            print_heap(heap, k, child_index, level + 1, child_prefix)

ARRAY = [5, 12, 64, 1, 37, 90, 91, 97, 12, 32, 46, 76, 23, 10]

heap7 = Heap7(ARRAY)
heap5 = Heap5(ARRAY)
heap2 = Heap2(ARRAY)

print("\nKopiec 7-arny:")
print_heap(heap7.array, k=7)

print("\nKopiec 5-arny:")
print_heap(heap5.array, k=5)

print("\nKopiec 2-arny:")
print_heap(heap2.array, k=2)