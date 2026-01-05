def longest(s1, s2):
    myStr = s1 + s2
    newStr =""
    for i in myStr:
        if not i in newStr:
            newStr += i
    sort = sorted(newStr)
    result =""
    for i in sort:
        result += i
        
    return result
    
   


s = "xxxxxbasdfghjklzxcvbnmbbgggfeferhyumukiki"
ss = "aaadffgjklthyhywvccqwertyuioplyttwqththhh"
print(longest(s,ss))