def correct_position(sentences):
    sentences = sentences.lower()
    message = ""
    myDict = {}
    ABCD = "abcdefghijklmnopqrstuvwxyz"
    count = 1
    for item in ABCD:
        myDict[item] = count
        count += 1
    for letter in sentences:
        if letter in ABCD:
            message += str(myDict[letter]) + " "
       
    return message

mySent = "hanita#"
print(correct_position(mySent))