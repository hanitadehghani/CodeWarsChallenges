def DNA(myStr):
    result = ""
    for item in myStr:
        if item == "A":
            result += "T"
        elif item == "T":
            result += "A"
        elif item == "C":
            result += "G"
        elif item == "G":
            result +="C"

    return result


atgc = "GGAATTACC"
print(DNA(atgc))

    
