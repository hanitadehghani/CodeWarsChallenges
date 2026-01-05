from pickle import FALSE
def true_false(stri):
    a = len(stri) - 1
    if stri[0] == stri[a] :
            
        result = True
    else:
        result = False
    return result
      
def count_true(lst):
    count = -1
    c = 0
    for item in lst:
       if true_false(item) == True :
            c += 1
            count = c
    return count

lst1 = ["abbba","akkjh","hsssh","mddm"]
print(count_true(lst1))


    
