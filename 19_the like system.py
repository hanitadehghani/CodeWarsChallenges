def like_system(names):
    countNames = len(names)
    message = ""
    
    if countNames == 0: 
        message += "no one likes this"
    elif countNames == 1:
        message += "{} likes this".format(names[0])
    elif countNames == 2:
        message += "{} and {} likes this".format(names[0], names[1])
    elif countNames == 3:
        message += "{}, {} and {} likes this".format(names[0], names[1], names[2])
    else:
        message += "{}, {} and {} others likes this".format(names[0], names[1], countNames-2)

    return message

lst = ["hanita", "helena", "helia", "hania"]
print(like_system(lst))