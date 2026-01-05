def odd_even(numbers):
    even = []
    for i in range(len(numbers)-1,-1,-1):
        if numbers[i] % 2 == 0:
            even.append(numbers[i])
            numbers.pop(i)
    if len(even) == 1:
        return even[0]
    else:
        return numbers[0]

lst = [2, 4, 0, 100, 11, 2602, 36]
print(odd_even(lst))