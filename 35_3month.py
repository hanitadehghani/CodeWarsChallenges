def season(month):
    if 1 <= month <= 3:
        result = 1
    elif 4 <= month <= 6:
        result = 2
    elif 7 <= month <= 9:
        result = 3
    else:
        result = 4
    return result

print(season(12))
