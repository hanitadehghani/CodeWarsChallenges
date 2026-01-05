def filter_string(s):
    num = "0123456789"
    result = ""
    for i in s:
        if i in num:
            result += i
    return int(result)
print(filter_string("han1t4"))