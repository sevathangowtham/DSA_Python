# array searching 
nums = [15, 25, 35, 45, 55, 65]
print(nums[3])
print(nums[0])
print(nums[-1])
nums[2] = 100
print(nums)

# linear search 
nums = [10, 20, 30, 40, 50]
target = 30
for i in range (len(nums)):
    if nums[i] == target:
        print('the target is :',nums[i])

#my excercise .
nums = [12, 25, 37, 48, 59, 64]
target = 48

found = False 

for i in range(len(nums)):
    if nums[i] == target:
        print("The target index is:", i)
        found = True

if found == False:
    print("Not found!")

#Running Best (Finding Maximum and Minimum).
nums = [12, 45, 23, 67, 34]
maximum = nums[0]
for i in range(len(nums)):
    if nums[i] > maximum:
        maximum = nums[i]
print('larget element is :', maximum)

# find the smallest value 

nums = [45, 12, 78, 23, 9, 56]
minimum = nums[0]
for i in range(len(nums)):
    if nums[i] < minimum:
        minimum = nums[i]
print('the malest valus is : ', minimum)

# findthe second largest 
nums = [45, 12, 78, 23, 9, 56]
largest = nums[0]
second_lagest = None
for i in range(len(nums)):
    current = nums[i]
    if current > largest:
        second_lagest = largest
        largest = current
    elif second_lagest is None or current > second_lagest:
        if current != largest:
            second_lagest = current
print('largest :', largest)
print('Second Largest :', second_lagest)

# find first occurrence of given list 
nums = [10, 20, 30, 20, 40, 20]
target = 20
for i in range(len(nums)):
    if nums[i] == target :
        print('the first occerrence is :', i)

        break

# count the occurrence 
nums = [10, 20, 30, 20, 40, 20, 50]
target = 20
count = 0
for i in range(len(nums)):
    if nums[i] == target :
        count += 1
print(f'total accurrent of {target} is', count)

#Find all occurrences of a target.
nums = [10, 20, 30, 20, 40, 20]
target = 20
indexes = []
for i in range(len(nums)):
    if nums[i] == target:
       indexes.append(i)
print(indexes)

#Find all values greater than a target
nums = [12, 45, 8, 67, 23, 90, 34]
target = 30
greate_30 = []
for i in range(len(nums)):
    if nums[i] > target:
        greate_30.append(nums[i])
print(greate_30)

#Filter even numbers

nums = [12, 45, 8, 67, 23, 90, 34]
even_no = []
for i in range(len(nums)):
    if nums[i] % 2 == 0:
        even_no.append(nums[i])
print(even_no)


# odd number 
nums = [12, 45, 8, 67, 23, 90, 34]
odd_no = []
for i in range(len(nums)):
    if nums[i] % 2 == 1:
        odd_no.append(nums[i])
print(odd_no)

#Sum of even numbers
nums = [12, 45, 8, 67, 23, 90, 34]
sum_even = 0

for i in range(len(nums)):
    if nums[i] % 2 == 0:
        sum_even += nums[i]
print('sum of even nimber ', sum_even)

# sum of odd number 

nums = [12, 45, 8, 67, 23, 90, 34]
sum_odd = 0

for i in range(len(nums)):
    if nums[i] % 2 == 1:
        sum_odd += nums[i]
print('sum of even nimber ', sum_odd)

#Count numbers greater than 30
nums = [12, 45, 8, 67, 23, 90, 34]
count = 0
for i in nums:
    if i >30:
        count += 1
print(count)

#Largest aand smalest number 
nums = [12, 45, 8, 67, 23, 90, 34]
max_val =nums[0]
min_val =nums[0]
for i in range(len(nums)):
    if nums[i] > max_val:
        max_val = nums[i]
    if nums[i] <min_val:
        min_val = nums[i]
print(max_val,min_val)

#Count positive, negative and zero values
nums = [10, -5, 0, 20, -3, 0, 8, -1]
positive = 0
negative = 0
zero_val = 0
for i in range(len(nums)):
    if nums[i] > 0 :
        positive += 1
    elif nums[i] < 0:
        negative += 1
    else:
        zero_val += 1
print(f'positive :{positive} ,negative :{negative}, zeros: {zero_val} ')

#  find the second smalest number 
nums = [45, 12, 78, 23, 9, 56]
smalest = nums[0]
second_smal = None
for i in range(len(nums)):
    current = nums[i]
    if current < smalest:
        second_smal = smalest
        smalest = current
    elif second_smal is None or current < second_smal:
        if current != smalest:
            second_smal = current
print('largest :', smalest)
print('Second Largest :', second_smal)

#find the 3rd smalest number 
nums = [45, 12, 78, 23, 9, 56, 12]

smalest = nums[0]
second_smal = None
third_smal = None

for i in range(len(nums)):
    current = nums[i]
    
    if current < smalest:
        third_smal = second_smal
        second_smal = smalest
        smalest = current
    elif current != smalest and (second_smal is None or current < second_smal):
        third_smal = second_smal
        second_smal = current
    elif current != smalest and current != second_smal and (third_smal is None or current < third_smal):
        third_smal = current

print('Smallest :', smalest)
print('Second Smallest :', second_smal)
print('Third Smallest :', third_smal)
