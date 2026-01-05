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
            message += str(myDict[letter])
    return message
def get_text_from_encode(dict,key):
    result = ""
    num = get_key_number(key)
    strNum = str(num)
    while True:
        for i in strNum:
            for j in dict:
    
                if int(i) == j:
                    result += dict[int(i)][0]
                    dict[int(i)].pop(0)
           
                     
        return result
d = {1: ['c', 'n', 'a', ' '],
 2: ['s', 't', 'r', 'o'],
  3: ['e', 'i', 'm', 'n'],
   4: ['e', 'o', 'i'],
    5: ['r', 'f', 't']}

print(get_text_from_encode(d,"crazy"))

