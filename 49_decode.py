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
    numList = []
    splits = num.split(",")
    for i in splits:
        numList.append(int(i))
    sortnum = sorted(numList)
    
    for i in myStr:
        myList.append(i)
    for n in sortnum:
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
def get_text_from_encode(dict,key,m):
    result = ""
    count = 0
    num = get_key_number(key)
    splits = num.split(",")
    while True:
        for i in splits:
            for j in dict:
                if len(dict[j]) == 0:
                       continue
                if count == m:
                        break
                if int(i) == j:
                    result += dict[int(i)][0]
                    dict[int(i)].pop(0)
                    count += 1
                    
                    if count == m:
                        break                    
        if count == m:
            break
    return result
def de_nico(key,m):
    a = get_key_number(key)
    b = get_dict_from_key(a,m)
    return get_text_from_encode(b,key,len(m)).strip()

print(de_nico("mlazbhfpir","cjufblwbrvmqpoiymsbiuoxhysudbmfrvyidcuysmq"))
#wlcvjfubbrmymiqopsibusumohxdybcdfsryvuiymq

