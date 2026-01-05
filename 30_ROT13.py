def next_letter(inp):
    
    ABCD = "abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz"
    for i in range(len(ABCD)):
        if ABCD[i] == inp:
           result = ABCD[i+13]
           break
           
        elif ABCD[i].upper() == inp.upper():
            result = ABCD[i+13].upper()
            break  
        if not inp in ABCD:
            result = inp
    return result

def rot13(text):
    r = ""
    for item in text:
        r += next_letter(item)
    return r

myInp = "hanita#1A"
print(rot13(myInp))