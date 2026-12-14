'''
Design a simplified dynamic array that: 
 Starts with a capacity of 2. 
 Stores elements in an array. 
 Doubles its capacity when it becomes full
'''

class DynamicArray:
    def __init__(self):
        self.capacity = 2
        self.size = 0
        self.array = [None] * self.capacity

    def append(self, element):
        if self.size == self.capacity:
            self._resize()
        self.array[self.size] = element
        self.size += 1

    def _resize(self):
        new_capacity = self.capacity * 2
        new_array = [None] * new_capacity
        for i in range(self.size):
            new_array[i] = self.array[i]
        self.array = new_array
        self.capacity = new_capacity

    def display(self):
        for i in range(self.size):
            print(self.array[i], end=' ')
        print()
        

array1 = DynamicArray()
array1.append(10)
array1.append(20)
array1.append(30)
array1.display()