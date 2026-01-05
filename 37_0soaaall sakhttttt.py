def checkout_time(customers,n):
    lst =[]
    a = 0
    time = 0
    while not customers == 0:
        for i in customers[a:n]:
            i -= 1
            lst.append(i)
        time += 1
        for q in lst:
            if q == 1:
                n += n
                a += 1

    return time

inp1 = [10,2,3,3]
inp2 = 2
print(checkout_time(inp1,inp2))






