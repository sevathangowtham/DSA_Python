# 1. Accessing dictionary values
student = {
    'name': 'Gowtham',
    'age': 21,
    'course': 'Data Science'
}

print(student['name'])
print(student['age'])
print(student['course'])

#Adding new wlement

student['city'] = 'Bengaluru'
print(student['city'])

# 3. Updating existing values
student['age'] = 30
print(student['age'])

#4. Removing elements
#use del to remove the element

del student['city']
print(student)

#Q1. Create a dictionary containing your name, age, and course. Print each value separately.

student = {'Name' : 'David',
           'Age' : 29,
           'Course': 'Artist'}
print('Name is :', student['Name'])
print('age is :', student['Age'])
print('Course is :', student['Course'])

#Q2. Add an element called city to your dictionary.
student['City'] = 'Mumbai'

print(student)

#Q3. Update the age in your dictionary.

student['Age'] = 35
print('updated age is :',student['Age'])

#Q4. Delete the course key from your dictionary.

del student['Course']

#Q5. Create this dictionary and calculate the total marks using a loop.

marks = {
    'Maths': 85,
    'Python': 90,
    'Science': 80,
    'English': 75
}
count = 0

for sub , mark in marks.items():
    count +=mark
print('total mark', count)