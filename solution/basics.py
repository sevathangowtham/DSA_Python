#list is collection of values to store inside one list.
numbers = [10 ,20,30,40,50]
print(numbers[0])# accession the 0 index to till 5th index
print(numbers[1])
print(numbers[2])
print(numbers[3])
print(numbers[4])

# basics list opperation.

print('access 0 index :', numbers[0])
print('append element at the last :', numbers.append(60))
print('insrt the element where we want :', numbers.insert(1,15))
print('remove the value which we need :', numbers.remove(15))
print('remve last element:' , numbers.pop())
print('lent of list', len(numbers))
print('sort ascending order :', numbers.sort())
print('reverse list', numbers.reverse())
print(numbers)

# list slicing
# list[start:end]
num = [5, 10 ,15,20,25] 
print(num[0:4])