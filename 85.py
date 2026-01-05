from typing import *
def is_it_a_num(s: str) -> str:
    n = "0123456789"
    num = ""
    for i in s:
        if i in n:
            num += i

    if len(num) == 11 and num[0] == "0":
        return num
    else:
        return  "Not a phone number"
    
