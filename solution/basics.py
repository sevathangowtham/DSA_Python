#list is collection of values to store inside one list.
numbers = [10 ,20,30,40,50]
print(numbers[0])# accession the 0 index to till 5th index
print(numbers[1])
print(numbers[2])
print(numbers[3])
print(numbers[4])

# basics list opperation.

print('access 0 index :', numbers[0])
print('append element at the last :', numbers.append(60))
print('insrt the element where we want :', numbers.insert(1,15))
print('remove the value which we need :', numbers.remove(15))
print('remve last element:' , numbers.pop())
print('lent of list', len(numbers))
print('sort ascending order :', numbers.sort())
print('reverse list', numbers.reverse())
print(numbers)

# list slicing
# list[start:end]
nums = [5, 10 ,15,20,25] 
print(nums[0:4])
print('access the first 3 values :', nums[:3])
print('access the index 2 to till end :', nums[2:])
print('reverse list', nums[: : -1])

# most DSA question and techniques.
# problem 1 largest number
p_one = [10 , 50 , 20 , 80,30]
largest = p_one[0]
for num in p_one:
    if num > largest:
        largest = num
print('largest is ',largest)

# problem 2 calculating a sum

p_two = [10, 50 ,30 ,50,20]
total = 0
for sum_list in p_two:
    total += sum_list
print('list of total values:',total)

# basics problem 3 Counting element 

p_three = [1,5,6,89,0,34]
count = 0
for i in p_three:
    count += i 
print('number of element in the list :',count)


# problem 4 reverse the list

p_four = [1,5,6,89,0,34]
reve = []
for i in range(len(p_four)  -1 ,-1 ,-1):
    reve.append(i)
print(reve)

# question 5 count he even number in the list.
p_five = [1,3,4,5,6,8,10,12,23,22]
total = 0
for i in p_five:
    if i % 2 == 0:
        total += 1
print('number of even number :', total)

# problem 6 find the smallest number
p_six = [45, 12, 89, 3, 27]
small = p_six[0]
for num in p_six:
   if num < small:
       small = num
print(small)

#problem 7 count how many odd values are there in the list. 
odd_v =[2, 5, 8, 11, 14, 17]
total = 0
for num in odd_v :
    if num % 2 ==1:
        total +=1 
print('number of odd number :',total)

# problem 8 calculate the even 
even_sum =[10, 15, 20, 25, 30]
sum_even = 0
for i in even_sum:
    if  i % 2 ==0:
        sum_even += i
print(sum_even)

# problem 9 second largestn
numbers =[10, 50, 30, 80, 60]

largest = numbers[0]
second_largest = numbers[0]

for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num

    elif num > second_largest and num != largest:
        second_largest = num

print("Second largest number:", second_largest)

# problem 10 find the sum of odd number.
sum_odd =[3, 6, 9, 12, 15, 18]
total = 0
for i in sum_odd:
    if  i % 2 == 1:
        total += i
print('sum of odd numbers :',total)

# problem 11 find how many numbers are greate then 20.
p_leven = [10, 25, 30, 15, 40, 5]
total = 0
for i  in p_leven:
    if i >20 :
        total +=1 
print('nember of element greate then 20 : ',total)

# problem problem 12 find the highist and lowest.
p_twele = [35, 12, 78, 4, 56]

highest = p_twele[0]
lowest = p_twele[0]

for num in p_twele:

    if num > highest:
        highest = num

    if num < lowest:
        lowest = num

print("Highest:", highest)
print("Lowest:", lowest)
print(f'finding hight and lowest the lowest is {lowest} and hight {highest}' )
# problem 13 find the second smalest number.
numbers = [45, 12, 89, 3, 27]

smallest = float('inf')
second_smallest = float('inf')

for num in numbers:
    if num < smallest:
        second_smallest = smallest
        smallest = num

    elif num < second_smallest and num != smallest:
        second_smallest = num

print('second smalest is',second_smallest)

#problem 14 create a new list store only positive number's 
p_fortune = [-5, 10, -2, 8, 0, -9, 15]
new_list =[]
for i in p_fortune:
    if i > 0:
        new_list . append (i)
print(new_list)

#================================================================================
# Loop concept. 
print('Looping')

numbers = [1,2,3,4,5,6]

for i in numbers: # loop will run n time based on input size. 
    print(i)

# how to print the first 10 numarical number 

for i in range(1, 11):
    print('the number is : ', i)

for i in range(2, 11, 2):
    print('increase  by 2 ',i)

#reverse 
for i in range(10 , 0 , -1):
    print(i)


numbers = [10, 20, 30]

for i in range(len(numbers)):
    print(numbers[i])

#loop problem sloving.
# problem 1
# print the number 1 to 20 using for loop.

for i in range (1 , 21):
    print(i)

#problem 2 print the even number 1 to 50.
for i in range(1 , 51):
    if i % 2 == 0:
        print(i)
# problem 3 print he reverse order 1 to 20 
for i in range(10 , 0 ,-1):
    print(i)

#problem 4231 print the sum of 1 to 10 
total = 0
for i in range (1, 11):
    total += i
print('sum of 1 to 10 :',total)

#problem 5 multiplication table 5 table. 
for i in range(1, 11):
    print(f'5 * {i} = {i * 5}')

#level 2
# problem 6 Print all numbers between 1 and 100 that are divisible by both 3 and 5
for i in range (1, 101):
    if i % 3 == 0 and i % 5 ==0:
        print(i)

# level 2 problem 2 find the factorial of 5 

#fact = 5 
result = 1
for i in range(1,6):
    result *= i
print(f'factorial of 5 is {result}')

#level 2 problem 3 count numper of degits are in list

n = '123456'
counts = 0
for i in n:
    counts += 1
print('number of digits :', counts)

# level 2 problem 4 is sum 1 to 50 wher number's are only divisible by 3 
sum__1_50 = 0
for i in range(1 , 51):
    if i % 3 == 0:
        sum__1_50 += i
print('sum of divisible by 3 ',sum__1_50)

# level 2 problem 5 pattern
for i in range(1, 6):
    for j in range(1 , i+1):
        print(j, end= '')
    print('')

# nested loop level 2

for i in range(1, 5):
    for j in range (1,4):
        print(i, j)


# nested loop pattern 

for i in range(1 , 5):
    for j in range (1 ,5):
        print('*' , end= '')
    print('')

for i in range (5 , 0 , -1):
    for j in range(1 , i+1):
        print(j, end=' ')
    print()

for i in range(1 , 6):
    for j in range(1 ,4):
        print(f'{i} * {j} = {i * j}')
    print('')

num =1
for i in range(1 , 5):
    for j in range (1 ,i +1):
        print(num , end= ' ')
        num += 1
    print('')