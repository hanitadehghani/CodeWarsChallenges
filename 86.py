import re


def is_it_a_num(s: str) -> str:
    a = ''.join(re.findall(r'\d+', s))
    b = [int(y) for x,y in enumerate(a)]
    for i in b:
        if i == 0 and len(b) == 11:
            return a
        else:
            return 'Not a phone number'
print(is_it_a_num("sjfniebienvr12312312312ehfWh"))