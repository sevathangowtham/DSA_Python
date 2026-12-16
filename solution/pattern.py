# all pattern that we can work on.

# problem 1 pattern
"""
* 
* *
* * *
* * * *
* * * * *
"""
for i in range (1, 6):
    for j in range(1 ,i+1):
        print('*', end = ' ')
    print('')

# problem 2 print the pattern 

"""
1
2 2
3 3 3
4 4 4 4
5 5 5 5 5
"""
for i in range(1 , 6):
    for j in range (1 , i+ 1):
        print(i , end= ' ')
    print('')

# problem 3 print the patern 
"""
1 2 3 4 5
1 2 3 4
1 2 3
1 2
1
"""
for i in range (5 ,0 , -1):
    for j in range (1 , i+1):
        print(j , end =' ')
    print('')

# problem 4 print the multiplication table
""" 
1 x 1 = 1
1 x 2 = 2
"""
for i in range(1 , 6):
    for j in range(1 , 4):
        print(f'{i} * {j} = {i * j}')
    print('')

# problem 5 patter 
"""
1
2 3
4 5 6
7 8 9 10
"""
num = 1
for i in range(1 ,5):
    for j in range (1 , i +1):
        print(num  , end = ' ')
        num = num +1
    print('')