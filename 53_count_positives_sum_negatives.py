from typing import *
def count_positives_sum_negatives(arr : List[int])-> List[int]:
    lst = []
    count = 0
    summation = 0
    for i in arr:
        if i > 0:
            count += 1
        elif i < 0:
            summation += i
    lst.append(count)
    lst.append(summation)
    # if len(arr) == 0:
    #     return lst
    a = sum(lst)
    if a == 0 and len(arr) == 0:
        return []

    return lst
print(count_positives_sum_negatives([]))