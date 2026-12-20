Understanding of DSA Complete beggner friendly

  1) whsat is O notation
  2) how and where to use when
  3) Cost: time and space complexity, with a "because" sentence
what is O notation?
well it say's when we have same problem or code also we have two different computer one took too much of time becauss the ram and computer might be faster we can't compare based on the seconds so we ask the step count.

'if my list get's bigger , how many more stept does my code take'

O which mean let assuem one simple thing just for the remamber purpose.
i have one magic bucket which does't havve anyone in the world but i have the amazing thing is we can keep that bucket inside the packet too but we can carry as many thing's which we need. so when i put one ball it will become that ball size the same way 'O notation will owrk'. 

## O(1) Constant time 
```it says im not care about any of the input size``` means it does not depends on input size, even the input is 5 or 5 million , it will move the steps we are mentioning which is one i[1] i = variable.

```even 5 or 20 the list size still O(1) as long as that number never grows when n grows.```

understand about contatin time : let say i have customer of 200 in day one after some day's i will get 1 lahk it as n number of users but i want only one name which im thinking ex: Devid i can follow in two way the one ```i can check box is it there in the bor or not ``` the another way i can use my name to find directly with the pocession. 

here the time complexsity come into picture. 
if i use for loop it grow as much as my input grows O(n)
constant time will not do that.O(1)

### example code. 

nums = [10 , 20 ,30 ,35,45]
print(nums[0])

## O(n): linear time

n = the number of items in the input.

O(n) means the number of steps grows in proportion to n.
Double the input, double the work.

Analogy: I have 10 student papers and I read each name once.
10 papers = 10 looks. 20 papers = 20 looks.

Code shape: one loop over the input.
    for n in nums:
        print(n)

  
## O(n2) 

imagin we have one list contain = [1,2,3,4,5,6] you have to nun the each item for n time so tht we call it as O(n2) 

O(n^2): a loop inside a loop. Steps = n x n.
For every item, I look at every item again.
Inner loop finishes fully before the outer moves on.
10 items = 100 steps. 1,000 items = 1,000,000 steps.
Side by side loops = O(n). Inside loops = O(n^2).
Where: brute force pair problems (Two Sum), "x in list" inside a loop.


## understand the Loop syntax

```for variable in sequence:```
```
numbers = [10, 20, 30, 40, 50]

for num in numbers:
    print(num)
```
the whole goal is that insted of printing element using the print statement with help of loop our is make it easy to print as meny number we want start with 0 ... n 

## Understanding range()

sytax :
```range(start, stop, step)```

start = starting of the number

stop = ending of the boudary

step = how many step that loop shoud take. 

sample code:

i need to print first 10 numarical numbers.

```
for i in range (1, 10):
    print(i)
```

for loop done 

now level 2 which is nested loop 
nested loop is nothing but one loop inside another loop.

example :
```
for i in range(1, 5):
    for j in range (1,4):
        print(i, j)
```
i = the is outer loop 
j = is inner loop

simple think's to keep 
every single iteration of outer loop the inner loop complete the all the iteration 
i = 5 
j = 6 

outer         inner output
1               1     1 1
1               2     1 2
1               3     1 3
1               4     1 4
1               5     1 5

it will continue till outer loop end.

## coding patter with nested loop
```
for i in range(1 , 5):
    for j in range (1 ,5):
        print('*' , end= '')
    print('')
```

## Python String 

understand ```string``` is sequence of charecter  enclosed insde the quotes.
```
name = "Gowtham"
city = 'Bangalore'
message = "Hello World"
```

these are all string  where we can use ('') single quots or ("") dobul quots 

### understanding of string indexing .
```word = 'PYTHON' ```
 P    Y   T   H  O   N 
 0    1   2   3  4   5
 P    Y   T   H  O   N 
 -6   -5 -4   -3 -2  -1

 ### 2. String slicing

 slicingmeans extracting part of the text 

``` word [start : stop]```
sample code 
```
word = "PYTHON"

print(word[0:3])
print(word[2:5])
print(word[1:4])
```

### 3. String length

the len() count number of charecter 
like 

i have HELLO we count them using len
word = 'HELLO'
print(len(word))
= 5

### 4. String traversal using loops 
we can accesss ever charecter using for

word = 'python'
for i in word :
    print(i)

### 5. Strings are immutable

sting are immutable which means we can not change directly existing charecter inside the string 

if ty 

word = 'Hello'

word[3]  'j'

it says typeERROR


### string method 

1. upper() and lower()
2. strip()
3. replace()
4. find()
5. count()
6. split()
7. join()
8. startswith() and endswith()

## Python Dictionaries.

dictionary will store the data key-per
student = {
    'name': 'Gowtham',
    'age': 21,
    'course': 'Data Science',
    'score': 90
}

key    values
name    Hantany
age      35
coruse  Physics    
score    90

### Next concept: Dictionary traversal

student = {
    'Name': 'David',
    'Age': 29,
    'Course': 'Artist'
}

### 1. Access keys
for key in student:
    print(key)

### 2. Access values
for value in student.values():
    print(value)

### 3. Access both keys and values
for key, value in student.items():
    print(key, value)

