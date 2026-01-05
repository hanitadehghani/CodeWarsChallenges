def fourseven(num):
    myDict = {"4" : "7", "7" : "4"}
    message = ""
    for item in str(num):
        try:
            message += myDict[item]
        except:
            return False
        
    return int(message)

print(fourseven(4747))
