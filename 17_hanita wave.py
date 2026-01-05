import time
import os
def mexican_wave(word):
    myList = []
    for i in range(len(word)):
       a = word[i].upper()
       b = word[0:i]
       c = word[i+1:]
       d = b + a + c
       myList.append(d)
    return myList
    
hanita = mexican_wave("hanita")
while True:
    for item in hanita:
        time.sleep(.1)
        os.system('cls')
        print(item)

    

