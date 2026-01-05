def msg(myStr):
    result = ""
    odd = []
    index = 0
    for i in range(len(myStr)):
        if not i % 2 == 0:
            odd.append(i)
    for j in range(len(myStr)):
        if j == len(myStr)-1:
            break
        top = ((j+1) * odd[index])
        if top > len(myStr):
            break 
        result += myStr[top]
        index += 1
    
    return result[::-1]

myString = "abcdefghijklmnopqrstuvwxyz1236789ABCDEFGHIJKLMN"
print(msg(myString))



            