def year_century(year):
    if year <= 100:
        result = 1
    elif year % 100 == 0:
        result = year // 100
    else:
        result = (year // 100) + 1

    return result
   
            

      

print(year_century(2001))