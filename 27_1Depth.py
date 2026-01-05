def compute_depth(n):
    r = ""
    nums = "0123456789"
    lst = []
    myList = ["0", "1", "2", "3", "4", "5", "6", "7", "8" ,"9"]
    finalLst = []
    number = 1
    while not sorted(finalLst) == myList: 
        result = n * number
        number += 1
        r = ""
        r+= str(result)
        lst = []
        for i in r:
            lst.append(i)
        for item1 in lst:
            for item2 in nums:
                if item1 == item2:
                    if not item1 in finalLst:
                        finalLst.append(item1)
                        if sorted(finalLst) == myList:
                            a = number-1                       
    return a

print(compute_depth(42))