def count_string(inp):
    count = 1
    myDict = {}
    sum = 0
    ABCD = "abcdefghijklmnopqrstuvwxyz"
    for item in ABCD:
        myDict[item] = count
        count +=1
    for i in inp:
        sum += myDict[i]
    return sum
    
print(count_string("hanita"))