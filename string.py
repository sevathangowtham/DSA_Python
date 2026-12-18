# string is squence of charecter enclosed insde the quots

word = 'Hello'
print('access 0 th position :', word[0])
print('access 1st position :', word[1])
print('access last position :', word[-1])
print('access 1st position :', word[-5])
print('reverse the str :',word[ :  :-1])

# string slicing 

word = 'HELLO'

print(word[0:3])
print(word[3 : 5])

# 3. String length

word = 'PYTHON'
print('Lenth of text :', len(word))

#4. String traversal using loops

word = 'python'
for i in word:
    print(i)

#Q1. Create a string called name with your name. Print its first character, last character, and length.
name = 'Gowtham'
print('first charecter :',name[0])
print('Last charecter :', word[-1])
print('Lenth of name :', len(word))

#Q2. Given word = 'PROGRAMMING', print PRO, GRAM, and MING using slicing
word = 'PROGRAMMING'
print(word[:3])
print(word[3:7])
print(word[7:])

#Q3. Given word = 'PYTHON', print every character on a separate line using a for loop.
word = 'PYTHON'
for i in word:
    print(i)

#Q4. Given word = 'COMPUTER', print the characters in reverse order using a loop.
word = 'COMPUTER'

for i in range(len(word)-1 ,-1 , -1):
    print(word[i])

#Q5. Given word = 'education', count how many vowels (a, e, i, o, u) it contains using a loop and condition.
word ='education'

count = 0
vowels = ['a' , 'e' , 'i' , 'o' ,'u']

for i in word.lower():
    if i in vowels:
        count += 1
print('Number of Vowels',count)

# String Method 
"""
1. strip()
2. lower and upper
3. find()
4. split()
5. join()
6. replace()"""