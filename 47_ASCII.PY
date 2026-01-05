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

def ASCII(dec):
    result = ""
    dec = lst_decimal(dec)
    for i in dec:
        result += chr(i)
    return result


print(ASCII([1010100, 1000101, 1010011, 1010100, 1000101, 100000, 1010100, 1011001,
 1010000, 1000101, 1010100, 100000, 1001011, 1001111, 1001111, 1001111, 1001111, 1001111,
  1001111, 1001111, 100000, 1011001, 1000001, 1000100, 1000101, 1010100, 1000101, 100000,
   1001110, 1000001, 1001110, 1010110, 1000101, 1010011, 1001000, 1010100, 1000101, 100000,
    1000010, 1001111, 1001111, 1000100, 1001001])) #ABC