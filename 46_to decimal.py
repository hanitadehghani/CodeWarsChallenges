def to_decimal(n):
    num = str(n)
    declst = []
    index = 0
    sum = 0
    bin = num[::-1]
    for i in range(len(num)):
        declst.append(2 ** i)
    for j in range(len(num)):
        dec = int(bin[j]) * declst[index]
        sum += dec
        index += 1
    return sum
def lst_decimal(inp):
    decLst = []
    for i in inp:
       decLst.append(to_decimal(i))
    return decLst




print(lst_decimal([100101,101001])) #[65, 66, 67]