'''
Given: numbers = [10, 20, 30, 40, 50] 
Write Python statements to: 
1. Add 60 at the end. 
2. Add 5 at the beginning. 
3. Insert 25 between 20 and 30. 
4. Delete 40. 
5. Delete the first element. 
'''

numbers = [10, 20, 30, 40, 50]
print('original:', numbers)

numbers.append(60)
print('5 added:', numbers)

numbers.insert(0, 5)
print(numbers)

for i in range (len(numbers)):
    if numbers[i] == 20:
        numbers.insert(i+1, 25)
        
print(numbers)

numbers.remove(40)
print(numbers)

numbers.pop(0)
print('First removed:', numbers)