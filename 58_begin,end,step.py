def sum_of_sequense_of_integers(begin,end,step):
    sum = 0
    if begin > end:
        return 0 
    for i in range(begin,end+1,step):
        sum += i
    return sum
print(sum_of_sequense_of_integers(2,2,2))