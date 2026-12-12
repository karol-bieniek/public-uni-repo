from Binary_Search_Tree import Binary_Search_Tree
from AVL_Tree import AVL_Tree

from random import randint
from matplotlib import pyplot as plt

import gc
import time

def generate_array(lenght: int, start: int = 1, stop: int = 30000) -> list:
    array = []
    for i in range(lenght):
        array.append(randint(start, stop))
    return array


def creation_graph(array_size=50000, save=False) -> None:
    bst_times = []
    avl_times = []
    elements = []

    array = generate_array(array_size)
    bst_tree = Binary_Search_Tree([])
    avl_tree = AVL_Tree([])


    for n in range(1000, len(array), 1000):
        elements.append(n)
        # BST
        bst_make_time = bst_tree.measure_insert_time(array[:n])
        bst_times.append(bst_make_time)
        # AVL
        avl_make_time = avl_tree.measure_insert_time(array[:n])
        avl_times.append(avl_make_time)

    plt.plot(elements, bst_times, label='Drzewo BST', marker='o')
    plt.plot(elements, avl_times, label='Drzewo AVL', marker='o')
    plt.xlabel("Liczba elementów")
    plt.ylabel("Czas (s)")
    plt.title("Utworzenie drzewa")
    plt.legend()
    plt.grid()
    if save:
        plt.savefig("wykresy/tworzenie.png")
    plt.show()
    plt.clf()



def search_graph(array_size=50000, save=False) -> None:
    bst_times = []
    avl_times = []
    elements = []

    array = generate_array(array_size)

    bst_tree = Binary_Search_Tree(array)
    avl_tree = AVL_Tree(array)

    for n in range(1000, len(array), 1000):
        elements.append(n)
        # BST
        bst_search_time = bst_tree.measure_search_time(array[:n])
        bst_times.append(bst_search_time)
        # AVL
        avl_search_time = avl_tree.measure_search_time(array[:n])
        avl_times.append(avl_search_time)

    plt.plot(elements, bst_times, label='Drzewo BST', marker='o')
    plt.plot(elements, avl_times, label='Drzewo AVL', marker='o')
    plt.xlabel("Liczba elementów")
    plt.ylabel("Czas (s)")
    plt.title("Szukanie w drzewie")
    plt.legend()
    plt.grid()
    if save:
        plt.savefig("wykresy/szukanie.png")
    plt.show()



def measure_remove_time(tree, array):
    gc_old = gc.isenabled()
    gc.disable()

    start = time.process_time()

    for element in array:
        tree.remove(element)

    stop = time.process_time()
    if gc_old:
        gc.enable()

    return stop - start


def remove_graph(array_size=50000, save=False) -> None:
    times = []
    elements = []
    array = generate_array(array_size)
    bst_tree = Binary_Search_Tree(array)

    for n in range(1000, len(array), 1000):
        bst_tree = Binary_Search_Tree(array)
        elements.append(n)
        time = measure_remove_time(bst_tree, array[:n])
        times.append(time)

    plt.plot(elements, times, label='Drzewo BST', marker='o')
    plt.xlabel("Liczba elementów")
    plt.ylabel("Czas (s)")
    plt.title("Usuwanie z drzewa")
    plt.legend()
    plt.grid()
    if save:
        plt.savefig("wykresy/usuwanie.png")
    plt.show()


