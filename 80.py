def vaporcode(s):
    result = ""
    s = s.replace(" ","")
    for i in s:
        result += i.upper() + "  "
    return result[:-2]
print(vaporcode("Why isn't my code working?"))