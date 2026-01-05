from typing import *


def greet(name):
    return "Hello, {} how are you doing today?".format(name)

# for python 3.6
# def greet(name):
#     return f'Hello, {name} how are you doing today?'


# def greet(name):
#     return 'Hello, ' + name + ' how are you doing today?'


# def greet(name: str) -> str:
#     myStr = "Hello,  how are you doing today?"
#     return myStr[:6] + " " + name + " " + myStr[8:]

print(greet("hanita"))
