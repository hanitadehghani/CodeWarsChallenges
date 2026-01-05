from typing import *
def greet(name:str) -> str:
    myStr = "Hello,  how are you doing today?"
    return myStr[:6] + " " + name +  " " + myStr[8:]
   

print(greet("hanita")) 