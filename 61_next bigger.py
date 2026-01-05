from typing import *
def next_bigger(n:int) -> int: #(144),414)
    strNum = str(n)
    result = ""
    if len(strNum) == 1:
        return -1
    for i in range(len(strNum)):
        if i == len(strNum)-2:
            result += strNum[len(strNum)-1] + strNum[len(strNum)-2]     
        result += strNum[i]

    if not int(result[:-2]) > n:
        return -1

    return int(result[:-2])
            


print(next_bigger(144))