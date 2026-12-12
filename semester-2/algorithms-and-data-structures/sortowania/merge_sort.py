
def merge_sort(array):
    if len(array) <= 1:
        return array
    else:
        pivot = len(array) // 2
        left = array[:pivot]
        right = array[pivot:]

        left = merge_sort(left)
        right = merge_sort(right)
        return merge(left, right)


def merge(left, right):
    merged_array = []
    left_id = 0
    right_id = 0
    while (left_id < len(left) and right_id < len(right)):
        if left[left_id] < right[right_id]:
            merged_array.append(left[left_id])
            left_id += 1
        else:
            merged_array.append(right[right_id])
            right_id += 1
    merged_array.extend(left[left_id:])
    merged_array.extend(right[right_id:])
    return merged_array


