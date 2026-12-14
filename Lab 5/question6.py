'''
Question 6: Insert at a Specific Position 
Write a function: insert_at_position(list, position, value)that inserts a 
value at a specified position. The function should reject invalid positions. 
'''
def insert_at_position(list, position, value):
    #while True:
    if position > len(list) or position < 0:
        while True:
            position = int(input(f'enter a valid position between 0 and {len(list)}: '))
            #if position <= len(list) and position >= 0:
            break
        #return f'invalid position. must be between 0 and {len(list)}'
    list.insert(position, value)
    return list





6#while True:
nums = [7,1,2]
index = int(input('enter position: '))
num = int(input('enter your number'))
new_nums = insert_at_position(nums, index, num)
print(new_nums)
