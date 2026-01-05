def least_larger(numbers,index):

    number = numbers[index] #find larrger numbers than a number
    myList = []
    for item in numbers:
        if item > number:
           myList.append(item)

    myIndex = 0
    ind = 0
    minimum = myList[0]
    for item in myList: #find the smallest number in the list
        if item < minimum:
            minimum = item

            for i in range(len(myList)):  #find index in mylist  
                if minimum == myList[i]:
                    myIndex = i
    for q in range(len(numbers)):#find idex in numbers
        if numbers[q] == myList[myIndex]:
            ind = q
            
      
        
    return ind  

   
lst = [4, 1, 3, 5, 6]
print(least_larger(lst,0)) 





    