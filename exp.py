"""def fizzBuzz(n):
    result = []
    for i in range(1, n+1):
        if i % 3 == 0 and i % 5 == 0:
            result.append('FizzBuzz')
        else:
            result.append(str(i))
    return result

print(fizzBuzz(100))    """

nums = [1,1,1,0,1,1]
"""count = 0
my_final = 0 
for i in nums:
    if i == 1 :
        count += i
        if count > my_final:
            my_final = count
    elif i == 0:
        count = 0
print(my_final)"""

#print(count)

"""count = 0
#final = 0
s = "Hello orld"
for i in range(len(s) -1 ,-1 ,-1):#
    if s[i]== ' ':
        break
    else :
        count += 1
print(count)"""

"""pal = '121'
frant =[]
back = []

for i in pal:
    frant .append(i)
for j in range(len(pal)-1,-1,-1):
    back.append(pal[j])
if frant == back:
    print('true')
else:
    print('false')"""

def removeElement( nums, val):
        k = 0 
        for i in range(len(nums)):
            if nums[i ] != val :
                k +=1
                

        return k    
print(removeElement([3,2,2,3,7,3,2,5], 2))