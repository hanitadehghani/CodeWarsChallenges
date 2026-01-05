def esrever(string):
    dont = {'?':1, '!':1, '.':1}
    reversed_string = ""
    if string == "":
       return string 
    if string[-1] in dont:
        d = string[-1]
        string = string[:-1]
    for i in range(len(string)-1,-1,-1):
            reversed_string += string[i]
    return reversed_string + d
print(esrever(''))