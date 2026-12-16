total= 0

for i in range(1,10):
    total += i

print(total)

import sys

print("Python version", sys.version)
print("Runing Inside", sys.prefix)


def shout(func):
    def wrapper():
        print("Before the function run")
        func()
        print("After the function run")
    return wrapper

@shout
def say_hello():
    print("Hello Support Desk")

say_hello()