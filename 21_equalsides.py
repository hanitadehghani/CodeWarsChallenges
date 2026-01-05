# [1,2,3,4,-1,4,3]
def sum_value(numbers):
    sum = 0    
    for number in numbers:
            sum += number
    return sum

def equalsides(lst):

    correctIndex = -1
    for i in range(1,len(lst)):
       if sum_value(lst[:i]) == sum_value(lst[i+1:]):
            correctIndex = i
            break

    return correctIndex
            
myLst = [1,2,3,4,-1,4,3]
print(equalsides(myLst))