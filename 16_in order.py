def in_order(lst):
    a = len(lst)-1
    for i in range(a):
        if lst[i] > lst[i+1]:
            result = False 
            break
        else:
            result = True     
    return result

myList = [1, 2, 4, 5, 19]
print(in_order(myList))





