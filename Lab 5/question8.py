'''
Given: marks = [67, 85, 92, 74, 92, 81, 68] 
Write a program to find the second-highest distinct mark without sorting the list. 

'''
marks = [67, 85, 92, 74, 92, 81, 68]
def second_highest(marks):
    first = marks[0]
    second = marks[0]
    
    for mark in marks:
        if mark > second and mark != first:
            if mark > first:
                second = first
                first = mark
            else:
                second = mark
        
    return second

print(second_highest(marks))