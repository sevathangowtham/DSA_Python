# two pointer is techniquess where we useed two variable to track position an in array or sting.
#instead of checking every posible pair using nested loop we move two position strategically.

nums = [2, 4, 6, 8, 10]

left = 0
right = len(nums) - 1
target = 14

while left < right:
    total = nums[left] + nums[right]

    if total == target:
        print(True)
        break
    elif left < right:
        left = left + 1
    else:
        right = right -1 
else:
    print(False)