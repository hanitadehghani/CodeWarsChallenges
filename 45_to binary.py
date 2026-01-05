def to_binary(n):
    bin = ""
    while True:
        m = n // 2
        if n % 2 == 0:
            bin += "0"
        else:
            bin += "1"
        n = m
        if m == 1 :
            bin += "1"
            break
        elif m == 0:
            break
        m = ""
       
    return bin[::-1]

        

    
print(to_binary(67))