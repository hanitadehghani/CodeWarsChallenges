def is_pangram(s):
    count = 0
    myDict = {}
    ABCD = "abcdefghijklmnopqrstuvwxyz"
    for item in ABCD:
        myDict[item] = 1
    for i in s:
        if i.lower() in myDict:
            count+=1
            myDict.pop(i.lower(),None)
    if count >= 26:
        return True
    else:
        return False

print(is_pangram("Aacdefghijklmnopqrstuvwxyz"))