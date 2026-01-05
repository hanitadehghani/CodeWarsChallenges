def in_array(a1, a2):
    myDict = {}
    myStr = ""
    for i in a2:
        myStr += i + ","
    for item in a1:
        if not myStr.find(item) == -1 :
            if not item in myDict:
                myDict[item] = 1       
              
    return sorted(myDict)


s1 =  ['ect', 'omm', 'wh', 'oint', 'he', 'ect', 'ple', 'vec', 'ommo',
 'byc', 'tion', 'he', 'ion', 'pini', 'or'] 
s2 = ['out', 'what', 'glad', 'browse', 'updated', 'a', 'have', 'does',
 'versioning;', 'your', 'apidock', 'is', 'I', 'does', '(since', 'you', 'I', 'for', 'I', 'you', 'sample;', 'have', 'comment', 'questions', 'ruby-doc.', 'reference', 'pointed', 'best', 'am', 'would']
print(in_array(s1,s2))
#['ion', 'oint', 'omm', 'or', 'ple', 'tion', 'wh']