def sort_the_odd(numbers):
    myOddNumber = []
    result = []
    for number in numbers:
        if not number % 2 == 0:
            myOddNumber.append(number)
    odd = sorted(myOddNumber)
    
    index = 0   
    for num in numbers:
        if num % 2 == 0 :
            result.append(num)
        elif not num % 2 == 0 :
            result.append(odd[index])
            index += 1           
    return result

lst = [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
print(sort_the_odd(lst))

