from pickle import FALSE
def true_false(stri): # first letter  == last letter
    result = FALSE # hahahaha what is it??? 
    for item in stri: # why loop for this Q????
        if stri[0] == stri[-1]:
            result = True
        else:
            result = False
    return result

mystr = "abbbcca"
print(true_false(mystr))

