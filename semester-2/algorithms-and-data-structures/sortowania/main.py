from bubble_sort import bubble_sort
from insertion_sort import insertion_sort
from selection_sort import selection_sort
from merge_sort import merge_sort
from quick_sort import quick_sort
from matplotlib import pyplot as plt
import time
import gc


def read_from_file(path, n):
    with open(path) as file:
        text = file.read()
        words = text.split()
    return words[:n]


def measure_sort_time(sort_function, data):
    gc_old = gc.isenabled()
    gc.disable()

    start = time.process_time()
    sort_function(data)
    stop = time.process_time()
    sort_time = stop - start

    if gc_old: gc.enable()
    return sort_time



def make_subplot(start, stop, step, sort_func, name, ax=None):
    lengths_array = []
    times_array = []

    for data_amount in range(start, stop, step):
        data = read_from_file("pan_tadeusz.txt", data_amount)

        lengths_array.append(data_amount)
        sort_time = measure_sort_time(sort_func, data)
        times_array.append(sort_time)

    if ax:
        ax.plot(lengths_array, times_array, label=f"{name}", marker="o")
        ax.set_xlabel("Liczba elementów")
        ax.set_ylabel("Czas sortowania (s)")
        ax.set_title(f"{name}")
        ax.legend()
        ax.grid()
    else:
        plt.clf()
        plt.plot(lengths_array, times_array, label=f"{name}", marker="o")
        plt.xlabel("Liczba elementów")
        plt.ylabel("Czas sortowania (s)")
        plt.title(f"{name}")
        plt.legend()
        plt.grid()
        plt.savefig(f"{name}.png")



def save_all_plots(start, stop, step):
    fig, axs = plt.subplots(2, 3, figsize=(14, 12))
    axs = axs.flatten()

    make_subplot(start, stop, step, bubble_sort, "Bubble sort", axs[0])
    make_subplot(start, stop, step, insertion_sort, "Insertion sort", axs[1])
    make_subplot(start, stop, step, selection_sort, "Selection sort", axs[2])
    make_subplot(start, stop, step, merge_sort, "Merge sort", axs[3])
    make_subplot(start, stop, step, quick_sort, "Quick sort", axs[4])
    axs[5].axis('off')

    plt.tight_layout()
    plt.savefig(f"sordasdsadts.png")


save_all_plots(1000, 10000, 1000)

# make_subplot(1000, 40000, 1000, merge_sort, "merge sort")
















# for i in range(1):
#     make_subplot(500, 50000, 500, merge_sort, "merge sort")
#     make_subplot(500, 50000, 500, quick_sort, "quick sort")
#     make_subplot(500, 7000, 500, bubble_sort, "bubble sort")
#     make_subplot(500, 7000, 500, insertion_sort, "insertion sort")
#     make_subplot(500, 7000, 500, selection_sort, "selection sort")
