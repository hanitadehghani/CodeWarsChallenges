def size(number):
    result = ""
    for i in range(number):
        if i % 2 == 0:
            result += "1"
        else:
            result += "0"
    return result


num = 5
out = size(num)
print(out)
