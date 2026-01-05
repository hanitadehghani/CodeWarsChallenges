def RBG(letters):
    myDict ={   "RR" : "R",
                "BB" : "B",
                "GG" : "G",
                "RG" : "B",
                "RB" : "G",
                "BG" : "R",
                "GR" : "B",
                "BR" : "G",
                "GB" : "R"
            }
    message=""
    while not len(letters) == 1:
        for i in range(0,len(letters)-1):
            message += myDict[letters[i]+letters[i+1]]
        letters =  message
        message = "" 
    return letters  
   

inp = "GRR"
print(RBG(inp))
