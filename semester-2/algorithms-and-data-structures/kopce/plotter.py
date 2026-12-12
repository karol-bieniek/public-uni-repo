from random import randint
from matplotlib import pyplot as plt
import time
import gc

from heap2 import Heap2
from heap5 import Heap5
from heap7 import Heap7


def generate_array(lenght: int, start: int, stop: int):
    array = []
    for i in range(lenght):
        array.append(randint(start, stop))
    return array




numbers_of_elements = []
heap2_times = []
heap5_times = []
heap7_times = []

heap2_extrack_times = []
heap5_extrack_times = []
heap7_extrack_times = []


# CREATE HEAP
for n in range(10000, 110000, 10000):
    array = generate_array(n, 1, 300000)

    numbers_of_elements.append(n)

    # HEAP 2
    # Create time
    gc_old = gc.isenabled()
    gc.disable()
    start = time.process_time()
    heap = Heap2(array)
    stop = time.process_time()
    heap_time = stop - start

    heap2_times.append(heap_time)

    # Extrack time
    start = time.process_time()
    for _ in range(n):
        heap.extract_max()
    stop = time.process_time()
    heap_time = stop - start

    heap2_extrack_times.append(heap_time)

    if gc_old: gc.enable()


    # HEAP 5
    # Create time
    gc_old = gc.isenabled()
    gc.disable()
    start = time.process_time()
    heap = Heap5(array)
    stop = time.process_time()
    heap_time = stop - start

    heap5_times.append(heap_time)

    # Extrack time
    start = time.process_time()
    for _ in range(n):
        heap.extract_max()
    stop = time.process_time()
    heap_time = stop - start
    heap5_extrack_times.append(heap_time)

    if gc_old: gc.enable()



    # HEAP 7
    # Create time
    gc_old = gc.isenabled()
    gc.disable()
    start = time.process_time()
    heap = Heap7(array)
    stop = time.process_time()
    heap_time = stop - start

    heap7_times.append(heap_time)

    # Extrack time
    start = time.process_time()
    for _ in range(n):
        heap.extract_max()
    stop = time.process_time()
    heap_time = stop - start
    heap7_extrack_times.append(heap_time)

    if gc_old: gc.enable()




# Create Heap
plt.plot(numbers_of_elements, heap2_times, label='Kopiec 2-arny', marker='o')
plt.plot(numbers_of_elements, heap5_times, label='Kopiec 5-arny', marker='o')
plt.plot(numbers_of_elements, heap7_times, label='Kopiec 7-arny', marker='o')
plt.xlabel("Liczba elementów")
plt.ylabel("Czas (s)")
plt.title("Stworzenie kopca")
plt.legend()
plt.grid()
plt.show()

# Extrack heap
plt.clf()
plt.plot(numbers_of_elements, heap2_extrack_times, label='Kopiec 2-arny', marker='o')
plt.plot(numbers_of_elements, heap5_extrack_times, label='Kopiec 5-arny', marker='o')
plt.plot(numbers_of_elements, heap7_extrack_times, label='Kopiec 7-arny', marker='o')
plt.xlabel("Liczba elementów")
plt.ylabel("Czas (s)")
plt.title("Operacja extrack_max()")
plt.legend()
plt.grid()
plt.show()