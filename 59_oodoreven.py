from typing import *
def odd_or_even(n:List[int]) -> str:
    summation = sum(n)
    # if len(n) == 0:

    if summation % 2 == 0:
        return "even"
    else:
        return "odd"
print(odd_or_even([0,1,4]))