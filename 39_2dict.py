def get_dict_from_key(num, myStr):
    myDict = {}
    myList = []
    strNum = str(num)
    for i in myStr:
        myList.append(i)
    for n in strNum:
        myDict[int(n)] = []

    while True:
        for j in myDict:
            myDict[j].append(myList[0])
            myList.pop(0)
            if len(myList) == 0:
                break
            
        if len(myList) == 0:
            break
    return myDict
            
print(get_dict_from_key(23154,"secretinformation"))