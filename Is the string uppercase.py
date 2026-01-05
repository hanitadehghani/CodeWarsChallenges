def is_uppercase(inp):
    for i in inp:
        if i != i.upper():
            return False

    return True


print(is_uppercase(">d\\W"))


# def is_uppercase(inp):
#     for i in inp:
#         if i == i.upper():
#             result = True
#         else:
#             result = False
#             break

#     return result
