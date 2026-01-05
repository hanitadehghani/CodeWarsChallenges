def get_count(sentence):
    count = 0
    vowelDict = {'a':1, 'e':1, 'i':1, 'u':1, 'o':1}
    for i in sentence:
        if i in vowelDict:
            count += 1
    return count
