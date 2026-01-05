from typing import *
def sum_no_duplicates(l:List[int]) -> int: #[1, 1, 2, 3]), 5
    myDict = {}
    sum = 0
    for item in l:
        if item in myDict:
            myDict[item] +=1    
        else:
            myDict[item] = 1
    
    for i in myDict:
        if myDict[i] == 1:
            sum += i
    return sum
print(sum_no_duplicates([1, 1, 2, 3]))