from typing import *
def remove_vowels(s:int)->int:
    result = ""
    vowelDict = {'a':1, 'e':1, 'i':1, 'u':1, 'o':1}
    for i in s:
        if not i.lower() in vowelDict:
            result += i
    return result
print(remove_vowels("This website is for losers LOL!"))

