def true_false(stri):
    a = len(stri) - 1
    if stri[0] == stri[a] :  
        result = True
    else:
        result = False
    return result

mystr = "abbbcca"
print(true_false(mystr))
