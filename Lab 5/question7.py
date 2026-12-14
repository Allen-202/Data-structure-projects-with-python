'''
Write a function that receives a list and a position, deletes the element at that position, and 
returns the deleted value. 
'''

def delete(list, position):
    print(f'{list[position]} deleted')
    list.pop(position)
    return list

print(delete([2, 4, 5, 6, 0, 8, 3], 3))