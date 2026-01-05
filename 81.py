from typing import *
def up_array(arr:List[int])->List[int]:
    lstNextNum = []
    num = ""
    if len(arr) == 0:
       return
    for i in arr:
        if i >= 0 and len(str(i)) ==1:
            num += str(i)
        else:
            return 
    num = int(num) + 1
    for i in(str(num)):
        lstNextNum.append(int(i))
    return lstNextNum

    



print(up_array([5, 3, 6, 10, 2, 5]))

