from typing import *
def get_middle(s:str)->str:
    result = ""
    r = 0
    for i in range(1,len(s)+1,1):
        r += i
    avr = r // len(s)

    if len(s) % 2 == 0:
        result += s[avr-1] + s[avr]  
    else:
        result += s[avr-1]
    return result


print(get_middle('test'))
