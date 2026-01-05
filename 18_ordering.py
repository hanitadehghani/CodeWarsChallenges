def find_number(str1): # return number
    nums = "123456789"
    for q in str1:
        if q in nums:
            return int(q)
       
def sorting(myStr):
    result = ""
    if(myStr == ""):
        return ""
    words = myStr.split(" ")
    myList = []
    for i in range(len(words)):
        myList.append("")

    for item in words:
        a = find_number(item)
        i = a-1
        myList[i] = item
        
    for q in myList:
        result += q + " "         
    result = result[0:-1] 

    return result

inp = "is2 thi1s t4est 3a"
print(sorting(inp))