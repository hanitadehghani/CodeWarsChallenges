def odd_even(numbers):
    for num in range(len(numbers),4):
        if not numbers[num] % 2 == 0:
            break
    for n in numbers:
        if n % 2 == 0 :
            break

         

    return n


         
            


lst = [2, 4, 0, 100, 11, 2602, 36]
print(odd_even(lst))