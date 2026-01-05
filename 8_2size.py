def size(number):
    str1 = "0"
    result = ""
    for i in range(number):
       result += str1
       if(str1 == "0"):
          str1 = "1"
       elif(str1 == "1"):
          str1 = "2"
       elif(str1 == "2"):
          str1  = "0"
            
    return result

num = 5
out = size(num)
print(out)


