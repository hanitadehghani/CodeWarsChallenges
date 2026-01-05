def sum_minimum(numbers):
    minimum1 = numbers[0]
    for i in numbers:
        if i < minimum1:
            minimum1 = i 
    numbers.remove(minimum1)        
    minimum2 = min(numbers)
    
    sum = minimum1 + minimum2
    return sum


lst = [7, 15, 12, 18, 22]
print(sum_minimum(lst))