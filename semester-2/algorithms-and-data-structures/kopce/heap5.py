from math import floor

array = [5, 12, 64, 1, 37, 90, 91, 97, 10, 13, 15, 21, 14, 54, 43, 53, 65, 64]

class Heap5:
    def __init__(self, given_array):
        self.array = given_array.copy()
        self.length = len(self.array)


        last_parent = floor((self.length-1) / 5)
        for i in range(last_parent, -1, -1):
            self.heapify(i)

    def heapify(self, parent):   # i to rodzic
        largest = parent     # zakładamy że rodzic jest największy

        children = [parent*5 + i for i in range(1, 6)]

        for child in children:
            if child < self.length and self.array[child] > self.array[largest]:
                largest = child

        if largest != parent:  # jeśli której dziecko było większe od rodzica
            self.array[parent], self.array[largest] = self.array[largest], self.array[parent]
            self.heapify(largest)       # sparwdzamy czy zamiana nic nie poposuła


    def insert(self, element):
        self.array.append(element)
        self.length += 1

        child = self.length - 1
        parent = floor((child-1) / 5)

        while child > 0 and self.array[child] > self.array[parent]:
            self.array[child], self.array[parent] = self.array[parent], self.array[child]
            child = parent
            parent = floor((child-1) / 5)

    def extract_max(self):
        if self.length == 0:
            return None
        max = self.array[0]

        self.array[0], self.array[self.length-1] = self.array[self.length-1], self.array[0] #zamiana 1 z ostatnim
        self.array.pop(self.length-1)   # usunięcie tego co był 1 elementem
        self.length -= 1

        self.heapify(0)
        return max



    def __str__(self):
        return str(self.array)


# heap = Heap5(array)
# print(heap)