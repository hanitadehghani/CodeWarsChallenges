def isPrime(number):
    #  453
    result = True
    for i in range(2,number):
        if(number % i == 0):
            result = False
            #adade hatman aval nist
    return result
print(isPrime(434))