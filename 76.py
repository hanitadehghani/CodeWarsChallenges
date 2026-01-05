def update_light(current):
    lightDict = {'green':'yellow','yellow':'red','red':'green'}
    return lightDict[current]
print(update_light('green'))