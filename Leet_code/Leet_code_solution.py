
#Fizz Buzz – 412	Loops, conditions
class Solution(object):
    def fizzBuzz(self, n):
        result = []
        for i in range(1 ,n +1):
            if i % 3 ==0 and i % 5 ==0:
                result.append('FizzBuzz')
            elif i % 3 ==0:
                result .append('Fizz')
            elif i % 5 == 0:
                result .append('Buzz')
            
            else :
                result.append(str(i))
        return result

#485. Max Consecutive Ones 
class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        count = 0
        my_final = 0 
        for i in nums:
            if i == 1 :
                count += i
                if count > my_final:
                    my_final = count
            elif i == 0:
                count = 0

        return my_final        

# 58. Length of Last Word
class Solution(object):
    def lengthOfLastWord(self, s):
        count =0
        for i in range(len(s) -1 ,-1 ,-1):
            if s[i]== ' ':
                if count > 0:
                    break
                
            else :
                count += 1
        return count
# 9. palindrom numbers

class Solution(object):
    def isPalindrome(self, x):
        x = str(x)

        left = 0
        right = len(x) - 1

        while left < right:
            if x[left] != x[right]:
                return False

            left += 1
            right -= 1

        return True

# remove the element 

class Solution(object):
    def removeElement(sef, nums, val):
        k = 0 
        for i in range(len(nums)):
            if nums[i ] != val :
                
                nums[k] = nums[i]
                k +=1
                

        return k  

#valid palindrom 

class Solution(object):
    def isPalindrome(self, s):
        left = []
        right = []

        for front in s.lower():
            if front.isalnum():
                left.append(front)

        for back in range(len(s) - 1, -1, -1):
            if s[back].isalnum():
                right.append(s[back].lower())

        if left != right:
            return False
        else:
            return True


# 217. Contains Duplicate

class Solution:
    def containsDuplicate(self, nums):
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False

## 121 – Best Time to Buy and Sell Stock
class Solution(object):
    def maxProfit(self, prices):
        minimum_price = prices[0]
        max_profit = 0

        for i in range(1, len(prices)):
            if prices[i] < minimum_price:
                minimum_price = prices[i]

            profit = prices[i] - minimum_price

            if profit > max_profit:
                max_profit = profit

        return max_profit

# Two Sum 

class Solution(object):
    def twoSum(self, nums, target):
        seen = {}
        for i in range(len(nums)):
            current = nums[i]
            needed = target - current
            if needed in seen:
                return [seen[needed],i]
            else:
                seen[current] = i 

# LeetCode 242 – Valid Anagram
class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False

        count = {}

        for i in s:
            if i in count:
                count[i] = count[i] + 1
            else:
                count[i] = 1

        for j in t:
            if j not in count:
                return False

            if count[j] == 0:
                return False

            count[j] = count[j] - 1

        return True