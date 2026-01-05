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
       
    return int(message)
        



print(get_key_number("crazy"))