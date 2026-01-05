def new_string(myStr):
    myDict = {}
    myStr = myStr.lower()
    for item in myStr:
        if item in myDict:
            myDict[item] +=1    
        else:
            myDict[item] = 1
    result =""
    for q in myStr:
        if myDict[q] >= 2:
            result += ")"
        elif myDict[q] < 2:
            result += "("

    return result

oldStr = "abana"
print(new_string(oldStr))