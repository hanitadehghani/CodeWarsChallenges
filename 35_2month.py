from unittest import result


def season(month):
    monthsList = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]]
    if month in monthsList[0]:
        result = 1
    elif month in monthsList[1]:
        result = 2
    elif month in monthsList[2]:
        result = 3
    elif month in monthsList[3]:
         result = 4
    return result
print(season(12))