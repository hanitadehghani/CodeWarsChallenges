def true_false(stri):   
    c = -1
    for i in range(len(stri)):
        if stri[0] == stri[i] :
            c = i
            result = True
        else:
            result = False

    return result
      
mystr = "abbbcca"
print(true_false(mystr))
