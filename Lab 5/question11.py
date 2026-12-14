'''
Create a class called MyList without using Python's built-in: 
 append() 
 insert() 
 remove() 
 pop() 
 index() 
Implement: 
 add() 
 insert() 
 delete() 
 search() 
 get() 
 set() 
 size() 
 display() 
'''
class MyList:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items += [item]

    def insert(self, index, item):
        if index < 0 or index > len(self.items):
            raise IndexError("Index out of bounds")
        self.items = self.items[:index] + [item] + self.items[index:]

    def delete(self, item):
        if item in self.items:
            self.items = [x for x in self.items if x != item]
        else:
            raise ValueError("Item not found in list")

    def search(self, item):
        for i in range(len(self.items)):
            if self.items[i] == item:
                return i
        return -1

    def get(self, index):
        if index < 0 or index >= len(self.items):
            raise IndexError("Index out of bounds")
        return self.items[index]

    def set(self, index, item):
        if index < 0 or index >= len(self.items):
            raise IndexError("Index out of bounds")
        self.items[index] = item

    def size(self):
        return len(self.items)

    def display(self):
        print(self.items)
        
        
mynumber = MyList()
mynumber.add(10)
mynumber.add(20)
mynumber.add(30)
mynumber.display()  # Output: [10, 20, 30]  