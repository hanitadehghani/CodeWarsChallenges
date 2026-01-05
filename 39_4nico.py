def get_key_number(inp):
    message = ""
    myDict = {}
    sortString = sorted(inp)
    count = 1
    for item in sortString:
        myDict[item] = count
        count += 1
    for letter in inp:
        if letter in sortString:
            message += str(myDict[letter]) + ","
       
    return message[:-1]

def get_dict_from_key(num, myStr):
    myDict = {}
    myList = []
    strNum = str(num)
    splits = num.split(",")
    for i in myStr:
        myList.append(i)
    for n in splits:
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

def get_encoded_text(d,maxlength):
    result =""
    count = 0
    sortedDict = dict(sorted(d.items()))
    while True:
        for i in sortedDict.values():
            if count == len(sortedDict.keys()):
                break
            if len(i) == 0:
                result += " "
                count+=1
            else:    
                result += i[0]
                i.pop(0)
             
        if len(result) >= maxlength:
            break   
    return result  
def nico(Stri, myKey):
    a = get_key_number(myKey)
    b = get_dict_from_key(a,Stri)
    return get_encoded_text(b,len(Stri))

print(nico("secretinformation","crazy"))

