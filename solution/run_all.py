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

