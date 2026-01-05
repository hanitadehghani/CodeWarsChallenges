def count_alphabetic(letters):
    # creat my dictionary
    count = 0
    myDict = {}
    letters = letters.lower()
    for item in letters:
        if item in myDict:
            myDict[item] +=1    
        else:
            myDict[item] = 1
    # find the letter that is more than twice
    for q in myDict:
        if myDict[q] >= 2:
            count += 1

    return count  

lst = "aAcvmvbba11"
print(count_alphabetic(lst))