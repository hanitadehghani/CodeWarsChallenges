def bozorg_taraz_2(numbers):
    lst = []
    for i in numbers:
        if i > 2:
            lst.append(i)
    return lst

myList = [4, 1, 3, 5, 2]
larger =  bozorg_taraz_2(myList)
print(larger)

