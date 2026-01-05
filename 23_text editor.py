def new_text(lst):
    myLst = []
    i = 1
    for item in lst:
        message = "{}:{}".format(i,item)
        myLst.append(message)
        i += 1
    return myLst

l = ["a","b", "c", "d"]
print(new_text(l))