def find_unique(numbers):
    myDict = {}
    for number in numbers:
        if number in myDict:
            myDict[number] +=1    
        else:
            myDict[number] = 1

    for item in numbers:
        if myDict[item] == 1:
            a = item

    return a


inp = [1,1,1,9,1]
print(find_unique(inp))