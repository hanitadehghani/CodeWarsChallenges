def building(floor):
    if 1<=floor<13:
        european = floor-1
    elif 13<floor:
        european = floor-2
    else:
        european = floor
    return european
print(building(1))