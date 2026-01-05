def make_letter(letter): # this challange can be written with a dictionary
    result = ""
    for i in letter:
        if i == "a":
            result += "b"
        elif i == "b":
            result += "a"
        elif i == "c":
            result += "c"

    return result


abc = "abbcbba"
out = make_letter(abc)
print(out)
