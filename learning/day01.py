total= 0

for i in range(1,10):
    total += i

print(total)

import sys

print("Python version", sys.version)
print("Runing Inside", sys.prefix)


# def shout(func):
#     def wrapper():
#         print("Before the function run")
#         func()
#         print("After the function run")
#     return wrapper

# @shout
# def say_hello():
#     print("Hello Support Desk")

# say_hello()

def say_hello():
    print("Hello")

x=say_hello # no bracket: no call, just another name for fun()

x() # call - print Hello

# passing and returning function 
def run_twice(f):
    f()
    f()

run_twice(say_hello) # print 2 time hello

def make_greeter():
    def inner():
        print("Hello Form Inner Fucntion")
    return inner  # it only return the function does not call 

g=make_greeter()

def sum(a:int,b:int,c:int) -> int:
    """Return sum of 3 numbers"""
    return a+b+c

def greet(name:str,greeting:str="Hello") -> str:
    """Return a String(greeting), default value is Hello"""
    return f"{greeting} {name}"

def min_max(numbers:list[int]) -> tuple[int,int]:
    """Return smallest and largest number"""
    return min(numbers), max(numbers)

def sum_of_digit(number: int) -> int:
    """Return sum of digit"""
    total=0
    while number > 0:
        rem = number % 10
        total += rem
        number = number // 10
    return total

print(sum(32,30,34))

print()
print(greet("Debasis","Good Morning"))

print()
print(greet(greeting="Welcome",name="Vivek"))

print()

low,high = min_max([12,3,4,67])
print(low,high)

print()
print(sum_of_digit(12376))

print()
#print(greet()) # TypeError

print()
print(sum("1","2","4"))