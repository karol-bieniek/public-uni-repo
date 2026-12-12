def selection_sort(array):
    length = len(array)

    for i in range(length-1):
        min_pos = i
        for j in range(i+1, length):
            if array[j] < array[min_pos]:
                min_pos = j
        temp = array[i]
        array[i] = array[min_pos]
        array[min_pos] = temp

    return array




