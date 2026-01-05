def upside_down(n1, n2):
    myDict = {  "0" : "0",
                "1" : "1",
                "6" : "9", 
                "8" : "8",
                "9" : "6"     
            }
    message = ""
    count = 0
    for i in range(n1,n2):
        message = ""
        for q in str(i):
            if str(q) in myDict:
                message += myDict[str(q)]
    
        if message[::-1]  == str(i):
            count += 1
    return count    


print(upside_down(0,10))