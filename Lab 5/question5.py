'''
Given: numbers = [10, 20, 10, 30, 20, 40, 30, 50] 
Write a program that removes duplicate values without using a set. The original order must be 
maintained. 
Expected result: [10, 20, 30, 40, 50] 
'''

numbers = [10, 20, 10, 30, 20, 40, 30, 50]

new_list = []

for number in numbers:
    if number not in new_list:
        new_list.append(number)
        
print(new_list)