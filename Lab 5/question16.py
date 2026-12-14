'''
Without using Python's built-in: 
len() 
max() 
min() 
count() 
write your own functions: 
my_len() 
my_max() 
my_min() 
my_count() 
'''

class MyList:
    def __init__(self):
        self.items = []

    def my_len(self):
        count = 0
        for _ in self.items:
            count += 1
        return count

    def my_max(self):
        if self.my_len() == 0:
            raise ValueError("max() arg is an empty sequence")
        max_value = self.items[0]
        for item in self.items:
            if item > max_value:
                max_value = item
        return max_value

    def my_min(self):
        if self.my_len() == 0:
            raise ValueError("min() arg is an empty sequence")
        min_value = self.items[0]
        for item in self.items:
            if item < min_value:
                min_value = item
        return min_value

    def my_count(self, value):
        count = 0
        for item in self.items:
            if item == value:
                count += 1
        return count

my_list = MyList()
my_list.items = [67, 45, 82, 71, 56, 90, 38]
print(my_list.my_len())
print(my_list.my_max())
print(my_list.my_min())
print(my_list.my_count(45))