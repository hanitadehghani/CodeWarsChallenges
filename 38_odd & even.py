def odd_even(numbers):
    myDict = {"even" : 0 , "odd" : 0}
    for i in numbers:
        if i % 2 == 0 : 
            myDict["even"] += 1      
        else:
            myDict["odd"] += 1
    
    

            
lst = [1, 3, 9, 21, 24, 33, 65]
print(odd_even(lst))