from math import floor

class Heap2:
    def __init__(self, given_array):
        self.array = given_array.copy()
        self.length = len(self.array)

        last_parent = floor((self.length-1) / 2)
        for i in range(last_parent,  -1, -1):
            self.heapify(i)


    def insert(self, element):
        self.array.append(element)
        self.length += 1

        child = self.length - 1
        parent = floor((child-1) / 2)

        while child > 0 and self.array[child] > self.array[parent]:
            self.array[child], self.array[parent] = self.array[parent], self.array[child]
            child = parent
            parent = floor((child-1) / 2)


    def extract_max(self):
        if self.length == 0:
            return None
        max = self.array[0]

        self.array[0], self.array[self.length-1] = self.array[self.length-1], self.array[0]
        self.array.pop(self.length-1)
        self.length -= 1

        self.heapify(0)
        return max


    def heapify(self, parent):
        largest = parent
        left = 2*parent + 1
        right = 2*parent + 2

        if  left < len(self.array) and self.array[left] > self.array[largest]:
            largest = left

        if right < len(self.array) and self.array[right] > self.array[largest]:
            largest = right

        if largest != parent:
            self.array[parent], self.array[largest] = self.array[largest], self.array[parent]
            self.heapify(largest)


    def __str__(self):
        return str(self.array)


