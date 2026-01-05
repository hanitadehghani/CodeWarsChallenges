def expended_form(number):
    myList = []
    result = ""
    b = ""
    strNumber = str(number)
    for i in range(len(strNumber)):
        if not int(strNumber[i]) == 0:
            a = strNumber[i]
            for r in range(len(strNumber[i+1:])):
                b += "0"
            c = a + b + " +"
            myList.append(c)
            b = ""
        elif int(strNumber[i])  == 0:
            continue
    
    for q in myList:
        result += q + " "
    result = result[0:-3] 
          
    return result
print(expended_form(4035058))