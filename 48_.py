from typing import *
def index(array: List[int], n : int) -> int: #[1, 2, 3, 4],2),9),    [5, 6], 0), 1),   [1, 3, 10, 100],3),1000000) 
        if n < len(array):
                return array[n] ** n
           
        return -1




print(index([1, 2, 3, 4],4))