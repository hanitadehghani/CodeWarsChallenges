def get_dict_from_key(keyNum, myStr):
    myDict = {}
    myList = []
    numList = []
    strNum = str(keyNum)
    for n in strNum:
        numList.append(n)
    sortnum = sorted(numList)
    sortStrNum = ""
    for i in sortnum:
        sortStrNum += i
    for i in myStr:
        myList.append(i)
    for n in sortStrNum:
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
print(get_dict_from_key(23154,"cseerntiofarmit on  "))