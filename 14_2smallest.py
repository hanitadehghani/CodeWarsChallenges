def smallest(numbers):
    
    minimum = numbers[0]

    for i in numbers:
        if i < minimum:
            minimum = i        
    return minimum
    
myList = [4, 1, 3, 5, 2]
b = smallest(myList)
print(b)