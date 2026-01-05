def get_encoded_text(d):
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
             
        if count == len(sortedDict.keys()):
            break   
    return result  
            
    
myDict = {  2: ['s', 't', 'r', 'o'],
            3: ['e', 'i', 'm', 'n'],
            1: ['c', 'n', 'a'],
            5: ['r', 'f', 't'],
            4: ['e', 'o', 'i']}


print(get_encoded_text(myDict))