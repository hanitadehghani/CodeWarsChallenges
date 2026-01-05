def supermarket(customers,n):
    # creat cash desk 
    cashDesk = []
    for i in range(n):
        cashDesk.append(0)
    t = 0
    while True:
        #passing time
        for j in range(len(cashDesk)):
            if not cashDesk[j] == 0:
                cashDesk[j] -= 1

        # append our customers in cashDesk
        for q in range(len(cashDesk)):
            if len(customers) == 0:
                break
            if cashDesk[q] == 0:
                cashDesk[q] = customers[0]
                customers.pop(0)  
        # checking for break the while loop
        hasNoneZero = False
        for r in range(len(cashDesk)):
            if not cashDesk[r] == 0:
                hasNoneZero = True
      
        if hasNoneZero == False:
            break
        
        t += 1
    return t    
print(supermarket([2, 3, 10],2))
