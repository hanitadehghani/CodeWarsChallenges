def DNA(myStr):
    mydict = {"A" : "T",
              "T" : "A",
              "C" : "G",
              "G" : "C"
            }
    message=""
    for item in myStr:
        message += mydict[item]
    return message




atgc = "GGAATTACC"
print(DNA(atgc))