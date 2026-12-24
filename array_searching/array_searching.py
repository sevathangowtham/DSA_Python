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