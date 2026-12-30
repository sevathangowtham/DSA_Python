# hashing 
# hashing is techniques used to sore teh information so that we find or check quiely 

#check whether an element has appeared before.
nums = [10, 20, 30, 10, 40]

seen = {}
for i in nums:
    if i in seen:
        print(f'duplicate is {i}')
        print(seen)
    else :
        seen[i] = True

#Task: Print every number that appears more than once.
nums = [5, 8, 12, 5, 20, 8, 30]
seen = {}

for i in nums:
    if i in seen:
        print(i)
    else :
        seen[i] = True

# Frequency Counting using a Dictionary.
nums = [4, 7, 4, 9, 7, 4]
count = {}
for i in nums:
    if i in count:
        count[i] = count[i] + 1 
    else:
        count[i] = 1 

print(count)

# Your practice
nums = [2, 5, 2, 8, 5, 2, 10]

counts = {}
for i in nums:
    if i in counts:
        counts[i] = nums[i] +1 
    else:
        counts[i] = 1 
print(counts)

# two sum 
nums = [2, 7, 11, 15]
target = 18
seen = {}
for i in range(len(nums)):
    current = nums[i]

    neede = target - current
    if neede in seen:
        print([seen[neede],i])
    else :
        seen[current] = i
# non repeating number 
nums = [4, 5, 1, 2, 1, 4, 5]
count = {}
for i in nums:
    if i in count:
        count[i] = count[i] + 1

        print('frequeny:', i)
    else:
        count[i] = 1
for i in nums:
    if count[i] == 1:
        print('non repeative number :', i)
        break
# Hashing – Anagram / Frequency Comparison
# to check wether two array contain same element with same frequiency 

#Problem: Given two lists, check whether they contain the same numbers with the same frequency.
arr1 = [4, 5, 4, 7, 4]
arr2 = [8, 4, 7, 5, 4]

count = {}

for i in arr1:
    if i in count:
        count[i] = count[i] + 1
    else:
        count[i] = 1

for j in arr2:  # Changed arr1 to arr2
    if j not in count:
        print(False)
        break

    if count[j] == 0:
        print(False)
        break

    count[j] = count[j] - 1

else:
    print(True)


# Covered 
'''
1. Duplicate detection.
2. Frequency counting.
3. Two Sum.
4. First non-repeating element.
5. Comparing frequencies between two arrays.
'''
