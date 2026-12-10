# O(1) Constant time. 
nums = [10 , 20 ,30 ,35,45] 
# i have list   it has len(nums) = 5 so my CONSTAIN time will not look 
# each pocession. IT look at the pocession which i needed. 
print(nums[0]) # it open the box insted of looking each bax based on the pocession.
print(nums[-1]) # look in the last box of first. 
print(len(nums))
nums.append(50)
first_and_last = nums[0] + nums[-1] # look at the pocession do it insted of cheacking each.
print(first_and_last)

# O(n) each time will look at the item like how we jave seen.
print('--' * 15)
list_1 = [1,2,3,4,5,6]
for i in list_1 :
    print(i)

print('--'*15)
#O(n2) it says  i will look at every item again. onece the inner loop fenish the out loop will move to the next step. 
list_2 = [10,20,30,40,50]

for i in list_2:
    for j in list_1:
        print(i , j)
