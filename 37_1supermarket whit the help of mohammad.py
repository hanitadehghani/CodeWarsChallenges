def supermarket_queue(queue,cashierCount):
    cashiers = []
    for i in range(cashierCount):
        cashiers.append(0)
    # [0,0] <= cashiers
    # [2,3,10] <= queue
    t = 0 
    while True:
    
        for i in range(len(cashiers)):
            if not cashiers[i] == 0:
                cashiers[i] -= 1
                
        for j in range(len(cashiers)):
            if len(queue) == 0:
                break
            if cashiers[j] == 0:
                cashiers[j] = queue[0]
                queue.pop(0)
                  
        hasNonZero = False
        for i in range(len(cashiers)):
            if not cashiers[i] == 0:
                hasNonZero = True 

        if hasNonZero == False and len(queue) == 0:
            break
        t += 1
                
    return t

supermarket_queue([2,3],2)
lst = [2,3,0]
