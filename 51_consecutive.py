from typing import *
def first_non_consecutive(arr:List[int]) -> int: #[1,2,3,4,6,7,8], 6
    for item in range(0,len(arr)-1):
        if not arr[item]+1 == arr[item+1]:
            return arr[item+1]

print(first_non_consecutive([1,2,3,4,6,7,8]))    