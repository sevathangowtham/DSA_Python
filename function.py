# what is function 

# function is nothing but reuseable think's let say i have to print somthing like hello world for 10 time's insted of printing every time hello world hello world we can just call them the fiction name.

def hello():
    print('hello world')

print(hello())

# function with parameters

def gread(name):
    print('Hell', name)
    # take away is we want to gread someone like saying hello or hi instead of writing every thime hello hi we can use parameater call funcion and give the arguments.
print(gread('Gowtham'))
print(gread('David'))
print(gread('Ben Stoke'))

# multiplication parameter

def add(a ,b):

    print('sum of two number is :', a + b)
print(add(5,3))

#find sqqare 
def square(a):
    print('square of : ', a * a)
print(square(5))
print(square(8))

# find the even number
def is_even(num):
    if num % 2 ==0:
        print(f'{num} is even number')
print(is_even(2))

# look the lokel and globle variable

# Localvariable we can use only inside the function and acess too inside the function.
# globlevariable = it's out side of the function and we can use where ever we want them 

#Local variable
def calculate():
    number = 100
    print(number)

calculate()

# globle variable

number = 100

def calculate():
    print(number)

calculate()
print(number)

# Level 1: Default arguments
# create a function called student and two argument with name and course

def student(name , course = 'Data Science'):
    print(f'name is {name} and course is {course}')

print(student('Gowtham'))
print(student('maxy', 'Artificial intelligence'))

#problem 2
#Default values in calculations create calculate bill
def calculate_bill(price = 103.6 , quantity = 5):
    return price * quantity
print('Total bill is :',calculate_bill())

# Level 2: Local and global variables
# Local variable
#create a function called calculate inside the function create variable nmber and print outside teh function

def calculate():
    number = 50
    print(number)
print(calculate())

#Global variable

score = 100
def update_score():
    score =200
    print(score)
print(update_score())

# leve 3 function calling other function 
# Create a two function one shod return addtion and multiplication 

def add(a , b):
    print('sum of a and b is :', a + b)

def multiplicataion(a,b):
    print('multiplication of two number :', a * b)

print(add(10,20))
print(multiplicataion(5,5))

#Three functions together
