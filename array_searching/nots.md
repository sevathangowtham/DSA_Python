## array searching 

### index access 

accessing element it's index O(1) time 

arrary =[1,2,3,4,5.n]

which means accessing first element or thousentelemnt take the same contsnt time asumings tanded [python list ]

example code 
```
nums = [10, 20, 30, 40, 50]

print(nums[0])
print(nums[2])
print(nums[4])
```
## Linear search 

concept :  linear search means finding element untill we find the target. somthink like checking every loker for examople i want some comics book's what i can do is if know the exact place i can go and take it directly what if i don't have idea where is it so on so in that case the O(n) will help us and as.

we can work with one of the code : problem is we need to find the targt of 30.

eample code. 
```
nums = [10, 20, 30, 40, 50]
target = 30
for i in range (len(nums)):
    if nums[i] == target:
        print('the target is :', i)
  ``` 
  ## hashing 

### understand the hashing?
hasing is techniques that store the information so that we can find or check quickly.
for example: 
i want to find the suttern books id i don't have any idea it take a time to find them but in this case the hasing help ***catalogue number ***  that number will helps us locat quickly.


## Where does hashing work?
```
Problem	                  Why hashing helps
Duplicate detection	        Remember previously seen values
Frequency counting	        Count how often values appear
Two Sum	                    Remember values while searching for a pair
Checking existence	        Quickly check whether a value is stored
Grouping data	            Group values using common keys
```
