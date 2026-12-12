
def bubble_sort(array):
    length = len(array)
    for i in range(length):
        for j in range(length - 1 - i):
            if array[j] > array[j+1]:
                temp = array[j+1]
                array[j+1] = array[j]
                array[j] = temp
    return array





